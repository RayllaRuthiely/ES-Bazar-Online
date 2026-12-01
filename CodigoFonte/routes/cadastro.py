from database.db import conectar_banco
from flask import Blueprint, render_template, request
from werkzeug.security import generate_password_hash

cadastro = Blueprint("cadastro", __name__)


@cadastro.route("/cadastro", methods=["GET", "POST"])
def pagina_cadastro():
    if request.method == "GET":
        return render_template("acesso.html")

    nome = request.form.get("nome", "").strip()
    email = request.form.get("email", "").strip()
    senha = request.form.get("senha", "")
    telefone = request.form.get("telefone", "").strip()

    senha_criptografada = generate_password_hash(senha)

    conexao = conectar_banco()
    cursor = conexao.cursor()

    comando_sql = """
        INSERT INTO USUARIO
        (NOME_USUARIO, EMAIL_USUARIO, SENHA_USUARIO, TELEFONE_USUARIO, ATIVO_USUARIO)
        VALUES (%s, %s, %s, %s, %s)
    """

    valores = (nome, email, senha_criptografada, telefone, 1)

    try:
        cursor.execute(comando_sql, valores)
        conexao.commit()
        return render_template(
            "acesso.html",
            mensagem="Usuário cadastrado com sucesso! Agora você já pode entrar.",
        )
    except Exception as erro:
        print("Erro ao cadastrar usuário:", erro)
        return render_template(
            "acesso.html", mensagem="Não foi possível realizar o cadastro."
        )
    finally:
        cursor.close()
        conexao.close()
