import logging
import os

from database.db import conectar_banco
from flask import Flask, jsonify, redirect, url_for
from routes.anuncio import anuncio
from routes.busca import busca
from routes.cadastro import cadastro
from routes.categoria import categoria
from routes.contato import contato
from routes.login import login
from routes.usuario import usuario

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "chave-desenvolvimento-bazar")

app.register_blueprint(cadastro)
app.register_blueprint(login)
app.register_blueprint(usuario)
app.register_blueprint(anuncio)
app.register_blueprint(categoria)
app.register_blueprint(busca)
app.register_blueprint(contato)


@app.route("/")
def inicio():
    return redirect(url_for("cadastro.pagina_cadastro"))


@app.route("/health")
def saude():
    versao = os.getenv("VERSAO", "desenvolvimento")
    try:
        conexao = conectar_banco()
        conexao.close()
    except Exception:
        app.logger.error("health: banco indisponivel")
        return jsonify(status="erro", banco="indisponivel", versao=versao), 503
    return jsonify(status="ok", banco="ok", versao=versao)


if __name__ == "__main__":
    app.run(debug=True)
