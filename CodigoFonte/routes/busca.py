from flask import Blueprint, abort, render_template, request

from database.db import conectar_banco

busca = Blueprint("busca", __name__)


@busca.route("/catalogo", methods=["GET"])
def catalogo():
    termo = request.args.get("busca", "").strip()
    categoria = request.args.get("categoria", "").strip()
    faixa_preco = request.args.get("preco", "").strip()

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

    sql += " ORDER BY a.DATA_PUBLICACAO_ANUNCIO DESC"

    try:
        cursor.execute(sql, tuple(valores) if valores else None)
        produtos = cursor.fetchall()
        return render_template(
            "index.html",
            produtos=produtos,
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
            (
                SELECT f.URL_FOTO
                FROM FOTO f
                WHERE f.ID_ANUNCIO = a.ID_ANUNCIO
                ORDER BY f.ORDEM_FOTO
                LIMIT 1
            ) AS foto
        FROM ANUNCIO a
        JOIN CATEGORIA c ON c.ID_CATEGORIA = a.ID_CATEGORIA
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
