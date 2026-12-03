import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import pooling

# Lê as variáveis do arquivo .env (que não vai para o GitHub)
load_dotenv()

_pool = None


def _obter_pool():
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name="bazar_pool",
            pool_size=15,
            pool_reset_session=True,
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "BAZAR_ONLINE"),
            connection_timeout=10,
        )
    return _pool


def conectar_banco():
    try:
        conexao = _obter_pool().get_connection()
        if not conexao.is_connected():
            conexao.reconnect(attempts=2, delay=1)
        return conexao
    except Exception:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "BAZAR_ONLINE"),
            connection_timeout=10,
        )
