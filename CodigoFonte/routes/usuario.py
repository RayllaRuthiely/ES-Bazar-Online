import base64
import io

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
from PIL import Image
from werkzeug.security import check_password_hash, generate_password_hash

usuario = Blueprint("usuario", __name__)

EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "webp"}


def arquivo_permitido(nome_arquivo):
    return (
        "." in nome_arquivo
        and nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS
    )


def comprimir_avatar_base64(arquivo_foto):
    """Redimensiona a foto de perfil para até 250x250px em JPEG (~15KB)."""
    dados_brutos = arquivo_foto.read()
    imagem = Image.open(io.BytesIO(dados_brutos))
    if imagem.mode in ("RGBA", "P"):
        imagem = imagem.convert("RGB")
    imagem.thumbnail((250, 250))
    buffer = io.BytesIO()
    imagem.save(buffer, format="JPEG", quality=75, optimize=True)
    conteudo_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{conteudo_base64}"


@usuario.route("/perfil", methods=["GET", "POST"])
def pagina_perfil():
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        flash("Faça login para acessar seu perfil.")
        return redirect(url_for("login.pagina_login"))

    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    try:
        # Garante que a coluna FOTO_USUARIO exista no banco (local ou Aiven)
        cursor.execute("SHOW COLUMNS FROM USUARIO LIKE 'FOTO_USUARIO'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE USUARIO ADD COLUMN FOTO_USUARIO LONGTEXT NULL")
            conexao.commit()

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
                    foto_base64 = None

                    if foto and foto.filename:
                        if arquivo_permitido(foto.filename):
                            foto_base64 = comprimir_avatar_base64(foto)
                            cursor.execute(
                                "ALTER TABLE USUARIO "
                                "MODIFY COLUMN FOTO_USUARIO LONGTEXT NULL"
                            )
                        else:
                            flash("Formato inválido. Use PNG, JPG ou WEBP.")
                            return redirect(url_for("usuario.pagina_perfil"))

                    if foto_base64:
                        cursor.execute(
                            """
                            UPDATE USUARIO
                            SET NOME_USUARIO = %s,
                                EMAIL_USUARIO = %s,
                                TELEFONE_USUARIO = %s,
                                FOTO_USUARIO = %s
                            WHERE ID_USUARIO = %s
                            """,
                            (nome, email, telefone, foto_base64, id_usuario),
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

            elif acao == "excluir_conta":
                senha_exclusao = request.form.get("senha_exclusao", "")
                cursor.execute(
                    "SELECT SENHA_USUARIO FROM USUARIO WHERE ID_USUARIO = %s",
                    (id_usuario,),
                )
                registro = cursor.fetchone()

                if not registro or not check_password_hash(
                    registro["SENHA_USUARIO"], senha_exclusao
                ):
                    flash("Senha incorreta. Não foi possível cancelar a conta.")
                else:
                    cursor.execute(
                        """
                        DELETE FROM FOTO
                        WHERE ID_ANUNCIO IN (
                            SELECT ID_ANUNCIO FROM ANUNCIO WHERE ID_USUARIO = %s
                        )
                        """,
                        (id_usuario,),
                    )
                    cursor.execute(
                        "DELETE FROM ANUNCIO WHERE ID_USUARIO = %s",
                        (id_usuario,),
                    )
                    cursor.execute(
                        "DELETE FROM USUARIO WHERE ID_USUARIO = %s",
                        (id_usuario,),
                    )
                    conexao.commit()
                    session.clear()
                    flash("Sua conta foi encerrada com sucesso.")
                    return redirect(url_for("login.pagina_login"))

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
