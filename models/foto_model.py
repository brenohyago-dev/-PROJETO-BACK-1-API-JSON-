import mysql.connector
from config import CONFIG_BANCO


def conectar_banco():
    return mysql.connector.connect(**CONFIG_BANCO)


def listar_todas_fotos():
    conexao = None
    cursor = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        consulta = """
            SELECT 
                f.id,
                f.titulo,
                f.descricao,
                f.url_imagem,
                DATE_FORMAT(f.data_publicacao, '%Y-%m-%d') AS data_publicacao,
                f.categoria,
                f.usuario_id,
                u.nome AS autor_nome,
                u.cargo AS autor_cargo
            FROM fotos f
            INNER JOIN usuarios u ON f.usuario_id = u.id
            ORDER BY f.data_publicacao DESC, f.id DESC
        """
        cursor.execute(consulta)
        fotos = cursor.fetchall()
        return fotos
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()


def listar_fotos_por_usuario(usuario_id):
    conexao = None
    cursor = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        consulta = """
            SELECT 
                f.id,
                f.titulo,
                f.descricao,
                f.url_imagem,
                DATE_FORMAT(f.data_publicacao, '%Y-%m-%d') AS data_publicacao,
                f.categoria,
                f.usuario_id,
                u.nome AS autor_nome,
                u.cargo AS autor_cargo
            FROM fotos f
            INNER JOIN usuarios u ON f.usuario_id = u.id
            WHERE f.usuario_id = %s
            ORDER BY f.data_publicacao DESC, f.id DESC
        """
        cursor.execute(consulta, (usuario_id,))
        fotos = cursor.fetchall()
        return fotos
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()


def inserir_nova_foto(titulo, descricao, url_imagem, data_publicacao, categoria, usuario_id):
    conexao = None
    cursor = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        comando_sql = """
            INSERT INTO fotos (titulo, descricao, url_imagem, data_publicacao, categoria, usuario_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        valores = (titulo, descricao, url_imagem, data_publicacao, categoria, usuario_id)
        cursor.execute(comando_sql, valores)
        conexao.commit()
        return cursor.lastrowid
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()
