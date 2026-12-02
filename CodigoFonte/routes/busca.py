from database.db import conectar_banco
from flask import Blueprint, render_template, request

busca = Blueprint("busca", __name__)


def garantir_tabela_foto(cursor):
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS FOTO (
            ID_FOTO INT AUTO_INCREMENT PRIMARY KEY,
            URL_FOTO VARCHAR(255) NOT NULL,
            ORDEM_FOTO INT DEFAULT 1,
            ID_ANUNCIO INT NOT NULL,
            FOREIGN KEY (ID_ANUNCIO) REFERENCES ANUNCIO(ID_ANUNCIO) ON DELETE CASCADE
        )
        """
    )


@busca.route("/catalogo", methods=["GET"])
def pagina_catalogo():
    termo = request.args.get("q", "").strip()
    categoria_id = request.args.get("categoria", "").strip()
    faixa_preco = request.args.get("preco", "").strip()

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    try:
        garantir_tabela_foto(cursor)
        conexao.commit()

        cursor.execute(
            "SELECT ID_CATEGORIA, NOME_CATEGORIA FROM CATEGORIA ORDER BY NOME_CATEGORIA"
        )
        categorias = cursor.fetchall()

        sql = """
            SELECT
                A.ID_ANUNCIO AS id,
                A.TITULO_ANUNCIO AS nome,
                A.PRECO_ANUNCIO AS preco,
                A.STATUS_ANUNCIO AS status,
                F.URL_FOTO AS foto
            FROM ANUNCIO A
            LEFT JOIN FOTO F ON F.ID_ANUNCIO = A.ID_ANUNCIO AND F.ORDEM_FOTO = 1
            WHERE A.ATIVO_ANUNCIO = 1
        """
        parametros = []

        if termo:
            sql += " AND A.TITULO_ANUNCIO LIKE %s"
            parametros.append(f"%{termo}%")

        if categoria_id.isdigit():
            sql += " AND A.ID_CATEGORIA = %s"
            parametros.append(int(categoria_id))

        if faixa_preco == "ate_10":
            sql += " AND A.PRECO_ANUNCIO <= 10"
        elif faixa_preco == "10_25":
            sql += " AND A.PRECO_ANUNCIO > 10 AND A.PRECO_ANUNCIO <= 25"
        elif faixa_preco == "acima_25":
            sql += " AND A.PRECO_ANUNCIO > 25"

        sql += " ORDER BY A.DATA_PUBLICACAO_ANUNCIO DESC"
        cursor.execute(sql, tuple(parametros))
        produtos = cursor.fetchall()

        return render_template(
            "index.html",
            produtos=produtos,
            categorias=categorias,
            filtros={"q": termo, "categoria": categoria_id, "preco": faixa_preco},
        )
    finally:
        cursor.close()
        conexao.close()


@busca.route("/produto/<int:id_anuncio>", methods=["GET"])
def detalhe_produto(id_anuncio):
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    try:
        garantir_tabela_foto(cursor)
        conexao.commit()

        cursor.execute(
            """
            SELECT
                A.ID_ANUNCIO AS id,
                A.TITULO_ANUNCIO AS nome,
                A.DESCRICAO_ANUNCIO AS descricao,
                A.PRECO_ANUNCIO AS preco,
                A.STATUS_ANUNCIO AS status,
                C.NOME_CATEGORIA AS categoria,
                U.NOME_USUARIO AS vendedor,
                U.TELEFONE_USUARIO AS telefone,
                F.URL_FOTO AS foto
            FROM ANUNCIO A
            JOIN CATEGORIA C ON C.ID_CATEGORIA = A.ID_CATEGORIA
            JOIN USUARIO U ON U.ID_USUARIO = A.ID_USUARIO
            LEFT JOIN FOTO F ON F.ID_ANUNCIO = A.ID_ANUNCIO AND F.ORDEM_FOTO = 1
            WHERE A.ID_ANUNCIO = %s AND A.ATIVO_ANUNCIO = 1
            """,
            (id_anuncio,),
        )
        produto = cursor.fetchone()
        if not produto:
            return "Produto não encontrado", 404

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
            "UPDATE ANUNCIO SET ATIVO_ANUNCIO = 0 WHERE TITULO_ANUNCIO = %s",
            ("Blusa de festa",),
        )
        conexao.commit()
        return "Blusa de festa removida! Pode voltar para /catalogo"
    finally:
        cursor.close()
        conexao.close()

