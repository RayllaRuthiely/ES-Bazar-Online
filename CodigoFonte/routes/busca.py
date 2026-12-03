import base64
import io

from database.db import conectar_banco
from flask import Blueprint, abort, render_template, request
from PIL import Image

busca = Blueprint("busca", __name__)


@busca.route("/catalogo", methods=["GET"])
def pagina_catalogo():
    termo = request.args.get("q", request.args.get("busca", "")).strip()
    categoria = request.args.get("categoria", "").strip()
    faixa_preco = request.args.get("preco", "").strip()

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT ID_CATEGORIA, NOME_CATEGORIA FROM CATEGORIA ORDER BY NOME_CATEGORIA"
        )
        categorias = cursor.fetchall()

        sql = """
            SELECT
                a.ID_ANUNCIO AS id,
                a.TITULO_ANUNCIO AS nome,
                a.DESCRICAO_ANUNCIO AS descricao,
                a.PRECO_ANUNCIO AS preco,
                a.STATUS_ANUNCIO AS status,
                c.NOME_CATEGORIA AS categoria,
                (
                    SELECT f.URL_FOTO
                    FROM FOTO f
                    WHERE f.ID_ANUNCIO = a.ID_ANUNCIO
                    ORDER BY f.ORDEM_FOTO
                    LIMIT 1
                ) AS foto
            FROM ANUNCIO a
            JOIN CATEGORIA c ON c.ID_CATEGORIA = a.ID_CATEGORIA
            WHERE a.ATIVO_ANUNCIO = 1
        """
        valores = []

        if termo:
            sql += " AND (a.TITULO_ANUNCIO LIKE %s OR a.DESCRICAO_ANUNCIO LIKE %s)"
            valores.extend([f"%{termo}%", f"%{termo}%"])

        if categoria:
            if categoria.isdigit():
                sql += " AND a.ID_CATEGORIA = %s"
                valores.append(int(categoria))
            else:
                sql += " AND c.NOME_CATEGORIA = %s"
                valores.append(categoria)

        if faixa_preco == "ate-30":
            sql += " AND a.PRECO_ANUNCIO <= %s"
            valores.append(30)
        elif faixa_preco == "30-60":
            sql += " AND a.PRECO_ANUNCIO > %s AND a.PRECO_ANUNCIO <= %s"
            valores.extend([30, 60])
        elif faixa_preco == "acima-60":
            sql += " AND a.PRECO_ANUNCIO > %s"
            valores.append(60)
        elif faixa_preco == "ate_10":
            sql += " AND a.PRECO_ANUNCIO <= %s"
            valores.append(10)
        elif faixa_preco == "10_25":
            sql += " AND a.PRECO_ANUNCIO > %s AND a.PRECO_ANUNCIO <= %s"
            valores.extend([10, 25])
        elif faixa_preco == "acima_25":
            sql += " AND a.PRECO_ANUNCIO > %s"
            valores.append(25)

        sql += " ORDER BY a.DATA_PUBLICACAO_ANUNCIO DESC"
        cursor.execute(sql, tuple(valores) if valores else None)
        produtos = cursor.fetchall()

        filtros = {
            "q": termo,
            "busca": termo,
            "categoria": categoria,
            "preco": faixa_preco,
        }
        return render_template(
            "index.html",
            produtos=produtos,
            categorias=categorias,
            filtros=filtros,
            busca=termo,
            categoria=categoria,
            preco=faixa_preco,
        )
    finally:
        cursor.close()
        conexao.close()


@busca.route("/produto/<int:id_produto>", methods=["GET"])
def detalhe_produto(id_produto):
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    sql = """
        SELECT
            a.ID_ANUNCIO AS id,
            a.TITULO_ANUNCIO AS nome,
            a.DESCRICAO_ANUNCIO AS descricao,
            a.PRECO_ANUNCIO AS preco,
            a.STATUS_ANUNCIO AS status,
            c.NOME_CATEGORIA AS categoria,
            u.NOME_USUARIO AS vendedor,
            u.TELEFONE_USUARIO AS telefone,
            u.EMAIL_USUARIO AS email,
            (
                SELECT f.URL_FOTO
                FROM FOTO f
                WHERE f.ID_ANUNCIO = a.ID_ANUNCIO
                ORDER BY f.ORDEM_FOTO
                LIMIT 1
            ) AS foto
        FROM ANUNCIO a
        JOIN CATEGORIA c ON c.ID_CATEGORIA = a.ID_CATEGORIA
        LEFT JOIN USUARIO u ON u.ID_USUARIO = a.ID_USUARIO
        WHERE a.ID_ANUNCIO = %s AND a.ATIVO_ANUNCIO = 1
    """

    try:
        cursor.execute(sql, (id_produto,))
        produto = cursor.fetchone()
        if produto is None:
            abort(404)
        return render_template("produto.html", produto=produto)
    finally:
        cursor.close()
        conexao.close()


@busca.route("/limpar-teste")
def limpar_teste():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute(
            """
            UPDATE ANUNCIO
            SET ATIVO_ANUNCIO = 0
            WHERE TITULO_ANUNCIO LIKE %s OR TITULO_ANUNCIO LIKE %s
            """,
            ("%Blusa de festa%", "%Blusa Moletom%"),
        )
        conexao.commit()
        return "Anúncios antigos removidos! Volte para /catalogo"
    finally:
        cursor.close()
        conexao.close()


@busca.route("/otimizar-fotos")
def otimizar_fotos():
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    otimizadas = 0
    try:
        cursor.execute(
            "SELECT ID_FOTO, URL_FOTO FROM FOTO WHERE URL_FOTO LIKE 'data:image%'"
        )
        fotos = cursor.fetchall()
        for f in fotos:
            if len(f["URL_FOTO"]) > 100_000:
                _, b64 = f["URL_FOTO"].split(",", 1)
                img = Image.open(io.BytesIO(base64.b64decode(b64)))
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                img.thumbnail((600, 600))
                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=75, optimize=True)
                novo_b64 = "data:image/jpeg;base64," + base64.b64encode(
                    buf.getvalue()
                ).decode("utf-8")
                cursor.execute(
                    "UPDATE FOTO SET URL_FOTO = %s WHERE ID_FOTO = %s",
                    (novo_b64, f["ID_FOTO"]),
                )
                otimizadas += 1
        conexao.commit()
        return f"{otimizadas} fotos otimizadas com sucesso! Volte para /catalogo"
    finally:
        cursor.close()
        conexao.close()
