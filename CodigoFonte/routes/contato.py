from flask import Blueprint, flash, redirect, url_for

from database.db import conectar_banco

contato = Blueprint("contato", __name__)


@contato.route("/produto/<int:id_produto>/contato", methods=["POST"])
def entrar_em_contato(id_produto):
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    sql = """
        SELECT u.TELEFONE_USUARIO, u.EMAIL_USUARIO
        FROM ANUNCIO a
        JOIN USUARIO u ON u.ID_USUARIO = a.ID_USUARIO
        WHERE a.ID_ANUNCIO = %s AND a.ATIVO_ANUNCIO = 1
    """

    try:
        cursor.execute(sql, (id_produto,))
        vendedor = cursor.fetchone()
        if vendedor:
            telefone = vendedor.get("TELEFONE_USUARIO")
            email = vendedor.get("EMAIL_USUARIO")
            if telefone:
                flash(f"Contato do vendedor: {telefone}")
            elif email:
                flash(f"Contato do vendedor: {email}")
            else:
                flash("O vendedor não informou dados de contato.")
        else:
            flash("Produto não encontrado.")
    finally:
        cursor.close()
        conexao.close()

    return redirect(url_for("busca.detalhe_produto", id_produto=id_produto))
