import os
import uuid

from database.db import conectar_banco
from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

usuario = Blueprint("usuario", __name__)

EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "webp"}


def arquivo_permitido(nome_arquivo):
    return (
        "." in nome_arquivo
        and nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS
    )


@usuario.route("/perfil", methods=["GET", "POST"])
def pagina_perfil():
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        flash("Faça login para acessar seu perfil.")
        return redirect(url_for("login.pagina_login"))

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    try:
        if request.method == "POST":
            acao = request.form.get("acao", "dados")

            if acao == "dados":
                nome = request.form.get("nome", "").strip()
                email = request.form.get("email", "").strip()
                telefone = request.form.get("telefone", "").strip()
                foto = request.files.get("foto")

                if not nome or not email or not telefone:
                    flash("Preencha nome, e-mail e telefone.")
                else:
                    nome_foto_salva = None

                    if foto and foto.filename:
                        if arquivo_permitido(foto.filename):
                            extensao = (
                                secure_filename(foto.filename).rsplit(".", 1)[1].lower()
                            )
                            nome_foto_salva = (
                                f"perfil_{id_usuario}_{uuid.uuid4().hex[:8]}.{extensao}"
                            )
                            pasta_uploads = os.path.join(
                                current_app.static_folder, "uploads"
                            )
                            os.makedirs(pasta_uploads, exist_ok=True)
                            foto.save(os.path.join(pasta_uploads, nome_foto_salva))
                        else:
                            flash("Formato de imagem inválido. Use PNG, JPG ou WEBP.")
                            return redirect(url_for("usuario.pagina_perfil"))

                    if nome_foto_salva:
                        cursor.execute(
                            """
                            UPDATE USUARIO
                            SET NOME_USUARIO = %s,
                                EMAIL_USUARIO = %s,
                                TELEFONE_USUARIO = %s,
                                FOTO_USUARIO = %s
                            WHERE ID_USUARIO = %s
                            """,
                            (nome, email, telefone, nome_foto_salva, id_usuario),
                        )
                    else:
                        cursor.execute(
                            """
                            UPDATE USUARIO
                            SET NOME_USUARIO = %s,
                                EMAIL_USUARIO = %s,
                                TELEFONE_USUARIO = %s
                            WHERE ID_USUARIO = %s
                            """,
                            (nome, email, telefone, id_usuario),
                        )

                    conexao.commit()
                    session["nome_usuario"] = nome
                    flash("Dados pessoais atualizados com sucesso!")

            elif acao == "senha":
                senha_atual = request.form.get("senha_atual", "")
                nova_senha = request.form.get("nova_senha", "")
                confirmar_senha = request.form.get("confirmar_senha", "")

                cursor.execute(
                    "SELECT SENHA_USUARIO FROM USUARIO WHERE ID_USUARIO = %s",
                    (id_usuario,),
                )
                registro = cursor.fetchone()

                if not registro or not check_password_hash(
                    registro["SENHA_USUARIO"], senha_atual
                ):
                    flash("Senha atual incorreta.")
                elif len(nova_senha) < 6:
                    flash("A nova senha deve ter pelo menos 6 caracteres.")
                elif nova_senha != confirmar_senha:
                    flash("A confirmação da nova senha não confere.")
                else:
                    nova_hash = generate_password_hash(nova_senha)
                    cursor.execute(
                        "UPDATE USUARIO SET SENHA_USUARIO = %s WHERE ID_USUARIO = %s",
                        (nova_hash, id_usuario),
                    )
                    conexao.commit()
                    flash("Senha alterada com sucesso!")

        cursor.execute(
            """
            SELECT ID_USUARIO, NOME_USUARIO, EMAIL_USUARIO,
                   TELEFONE_USUARIO, FOTO_USUARIO
            FROM USUARIO
            WHERE ID_USUARIO = %s
            """,
            (id_usuario,),
        )
        dados_usuario = cursor.fetchone()
        return render_template("perfil.html", usuario=dados_usuario)

    except Exception:
        conexao.rollback()
        flash("Não foi possível salvar as alterações.")
        return redirect(url_for("usuario.pagina_perfil"))
    finally:
        cursor.close()
        conexao.close()
