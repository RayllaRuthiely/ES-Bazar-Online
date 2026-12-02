import logging
import os

from database.db import conectar_banco

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("expirar_anuncios")

DIAS_PARA_EXPIRAR = int(os.getenv("DIAS_PARA_EXPIRAR", "90"))


def expirar_anuncios():
    """Desativa anúncios antigos. Rodar duas vezes dá o mesmo resultado."""
    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute(
            """
            UPDATE ANUNCIO
            SET ATIVO_ANUNCIO = 0
            WHERE ATIVO_ANUNCIO = 1
              AND DATA_PUBLICACAO_ANUNCIO < NOW() - INTERVAL %s DAY
            """,
            (DIAS_PARA_EXPIRAR,),
        )
        conexao.commit()
        return cursor.rowcount
    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    total = expirar_anuncios()
    log.info("anuncios_expirados total=%s", total)
