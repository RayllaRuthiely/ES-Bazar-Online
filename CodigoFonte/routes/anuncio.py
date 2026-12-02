import base64
import logging
from datetime import datetime

from database.db import conectar_banco
from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

anuncio = Blueprint("anuncio", __name__)
log = logging.getLogger(__name__)

# Limites iguais aos das colunas da tabela ANUNCIO
TAMANHO_MAXIMO_TITULO = 50
TAMANHO_MAXIMO_DESCRICAO = 100
EXTENSOES_PERMITIDAS = {"jpg", "jpeg", "png", "webp"}
STATUS_INICIAL = "Disponível"  # RN-02
STATUS_PERMITIDOS = {"Disponível", "Reservado", "Vendido"}
ID_USUARIO_TEMPORARIO = 1


def validar_anuncio(
    titulo, descricao, preco_texto, id_categoria, nome_foto, ids_categorias
):
    """Regras do anúncio (HU-02, CA-01.2, RN-01). Devolve a lista de erros."""
    erros = []

    if not titulo or not preco_texto or not id_categoria or not nome_foto:
        erros.append("Preencha os dados obrigatórios do anúncio")
        return erros

    if len(titulo) > TAMANHO_MAXIMO_TITULO:
        erros.append(f"O título deve ter até {TAMANHO_MAXIMO_TITULO} caracteres")

    if len(descricao) > TAMANHO_MAXIMO_DESCRICAO:
        erros.append(f"A descrição deve ter até {TAMANHO_MAXIMO_DESCRICAO} caracteres")

    try:
        preco = float(preco_texto.replace(",", "."))
        if preco <= 0:
            erros.append("O preço deve ser maior que zero")
    except ValueError:
        erros.append("Informe um preço válido")

    if not id_categoria.isdigit() or int(id_categoria) not in ids_categorias:
        erros.append("Escolha uma categoria válida")

    extensao = nome_foto.rsplit(".", 1)[-1].lower() if "." in nome_foto else ""
    if extensao not in EXTENSOES_PERMITIDAS:
        erros.append("A foto deve ser JPG, JPEG, PNG ou WEBP")

    return erros


def buscar_categorias():
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT ID_CATEGORIA, NOME_CATEGORIA FROM CATEGORIA ORDER BY NOME_CATEGORIA"
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conexao.close()


@anuncio.route("/novo-anuncio", methods=["GET", "POST"])
def novo_anuncio():
    categorias = buscar_categorias()

    if request.method == "GET":
        return render_template("anuncios.html", categorias=categorias, dados={})

    titulo = request.form.get("titulo", "").strip()
    descricao = request.form.get("descricao", "").strip()
    preco_texto = request.form.get("preco", "").strip()
    id_categoria = request.form.get("categoria", "").strip()
    foto = request.files.get("foto")
    nome_foto = foto.filename if foto else ""

    ids_categorias = {c["ID_CATEGORIA"] for c in categorias}
    erros = validar_anuncio(
        titulo, descricao, preco_texto, id_categoria, nome_foto, ids_categorias
    )

    if erros:
        return render_template(
            "anuncios.html",
            categorias=categorias,
            erros=erros,
            dados=request.form,
        ), 422

    preco = float(preco_texto.replace(",", "."))
    id_usuario = session.get("id_usuario", ID_USUARIO_TEMPORARIO)

    # Converte a foto para Base64 para persistir no banco mesmo após reinício do Render
    extensao = nome_foto.rsplit(".", 1)[-1].lower()
    mime = "jpeg" if extensao in {"jpg", "jpeg"} else extensao
    conteudo_base64 = base64.b64encode(foto.read()).decode("utf-8")
    url_foto = f"data:image/{mime};base64,{conteudo_base64}"

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS FOTO (
                ID_FOTO INT AUTO_INCREMENT PRIMARY KEY,
                URL_FOTO LONGTEXT NOT NULL,
                ORDEM_FOTO INT DEFAULT 1,
                ID_ANUNCIO INT NOT NULL,
                FOREIGN KEY (ID_ANUNCIO)
                REFERENCES ANUNCIO(ID_ANUNCIO) ON DELETE CASCADE
            )
            """
        )
        cursor.execute("ALTER TABLE FOTO MODIFY COLUMN URL_FOTO LONGTEXT NOT NULL")

        cursor.execute(
            """
            INSERT INTO ANUNCIO
            (TITULO_ANUNCIO, DESCRICAO_ANUNCIO, PRECO_ANUNCIO, STATUS_ANUNCIO,
             ATIVO_ANUNCIO, DATA_PUBLICACAO_ANUNCIO, ID_USUARIO, ID_CATEGORIA)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                titulo,
                descricao,
                preco,
                STATUS_INICIAL,
                1,
                datetime.now(),
                id_usuario,
                int(id_categoria),
            ),
        )
        id_anuncio = cursor.lastrowid

        cursor.execute(
            "INSERT INTO FOTO (URL_FOTO, ORDEM_FOTO, ID_ANUNCIO) VALUES (%s, %s, %s)",
            (url_foto, 1, id_anuncio),
        )
        conexao.commit()
        log.info("anuncio_publicado id=%s usuario=%s", id_anuncio, id_usuario)

    except Exception as erro:
        conexao.rollback()
        log.error("publicar_anuncio falhou: %s", type(erro).__name__)
        return render_template(
            "anuncios.html",
            categorias=categorias,
            erros=["Não foi possível publicar o anúncio. Tente novamente."],
            dados=request.form,
        ), 500

    finally:
        cursor.close()
        conexao.close()

    produto = {
        "id": id_anuncio,
        "nome": titulo,
        "preco": preco,
        "status": STATUS_INICIAL,
        "foto": url_foto,
    }
    return render_template("sucesso_anuncio.html", produto=produto), 201


@anuncio.route("/meus-anuncios", methods=["GET"])
def meus_anuncios():
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        flash("Faça login para acessar seus anúncios.")
        return redirect(url_for("login.pagina_login"))

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute(
            """
            SELECT
                ID_ANUNCIO AS id,
                TITULO_ANUNCIO AS nome,
                PRECO_ANUNCIO AS preco,
                STATUS_ANUNCIO AS status
            FROM ANUNCIO
            WHERE ID_USUARIO = %s AND ATIVO_ANUNCIO = 1
            ORDER BY DATA_PUBLICACAO_ANUNCIO DESC
            """,
            (id_usuario,),
        )
        produtos = cursor.fetchall()
        return render_template("meus_anuncios.html", produtos=produtos)
    finally:
        cursor.close()
        conexao.close()


@anuncio.route("/alterar-status/<int:id_anuncio>", methods=["POST"])
def alterar_status(id_anuncio):
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        flash("Faça login para alterar o status do anúncio.")
        return redirect(url_for("login.pagina_login"))

    novo_status = request.form.get("status", "").strip()
    if novo_status not in STATUS_PERMITIDOS:
        flash("Status inválido.")
        return redirect(url_for("anuncio.meus_anuncios"))

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute(
            """
            UPDATE ANUNCIO
            SET STATUS_ANUNCIO = %s
            WHERE ID_ANUNCIO = %s AND ID_USUARIO = %s AND ATIVO_ANUNCIO = 1
            """,
            (novo_status, id_anuncio, id_usuario),
        )
        conexao.commit()
        flash("Status do anúncio atualizado!")
    except Exception as erro:
        conexao.rollback()
        log.error("alterar_status falhou: %s", type(erro).__name__)
        flash("Não foi possível atualizar o status.")
    finally:
        cursor.close()
        conexao.close()

    return redirect(url_for("anuncio.meus_anuncios"))


@anuncio.route("/remover-anuncio/<int:id_anuncio>", methods=["POST"])
def remover_anuncio(id_anuncio):
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        flash("Faça login para remover um anúncio.")
        return redirect(url_for("login.pagina_login"))

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        # Exclusão lógica respeitando a coluna ATIVO_ANUNCIO da tabela
        cursor.execute(
            """
            UPDATE ANUNCIO
            SET ATIVO_ANUNCIO = 0
            WHERE ID_ANUNCIO = %s AND ID_USUARIO = %s
            """,
            (id_anuncio, id_usuario),
        )
        conexao.commit()
        flash("Anúncio removido com sucesso!")
    except Exception as erro:
        conexao.rollback()
        log.error("remover_anuncio falhou: %s", type(erro).__name__)
        flash("Não foi possível remover o anúncio.")
    finally:
        cursor.close()
        conexao.close()

    return redirect(url_for("anuncio.meus_anuncios"))
