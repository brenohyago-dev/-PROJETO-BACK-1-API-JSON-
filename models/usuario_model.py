import mysql.connector
from config import CONFIG_BANCO


def conectar_banco():
    return mysql.connector.connect(**CONFIG_BANCO)


def autenticar_usuario(email, senha_hash):
    conexao = None
    cursor = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        consulta = """
            SELECT id, nome, email, cargo
            FROM usuarios
            WHERE email = %s AND senha = %s
        """
        cursor.execute(consulta, (email, senha_hash))
        usuario = cursor.fetchone()
        return usuario
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()
