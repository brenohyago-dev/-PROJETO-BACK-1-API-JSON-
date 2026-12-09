import html
from datetime import datetime
from flask import Blueprint, jsonify, render_template, request, session
from models.foto_model import listar_todas_fotos, listar_fotos_por_usuario, inserir_nova_foto

foto_bp = Blueprint('foto', __name__)


@foto_bp.route('/', methods=['GET'])
def pagina_inicial():
    return render_template('index.html')


@foto_bp.route('/api/fotos', methods=['GET'])
def buscar_fotos():
    try:
        fotos = listar_todas_fotos()
        return jsonify({'status': 'sucesso', 'total': len(fotos), 'dados': fotos}), 200
    except Exception:
        return jsonify({'status': 'erro', 'mensagem': 'Falha interna ao consultar fotos.'}), 500


@foto_bp.route('/api/usuarios/<int:usuario_id>/fotos', methods=['GET'])
def buscar_fotos_por_usuario(usuario_id):
    try:
        fotos = listar_fotos_por_usuario(usuario_id)
        return jsonify({'status': 'sucesso', 'usuario_id': usuario_id, 'total': len(fotos), 'dados': fotos}), 200
    except Exception:
        return jsonify({'status': 'erro', 'mensagem': 'Falha interna ao consultar fotos do usuario.'}), 500


@foto_bp.route('/api/fotos', methods=['POST'])
def cadastrar_foto():
    if 'usuario_id' not in session:
        return jsonify({'status': 'erro', 'mensagem': 'Acesso negado. Faca login para cadastrar novas fotos.'}), 401
    if not request.is_json:
        return jsonify({'status': 'erro', 'mensagem': 'Envie os dados da foto em formato JSON.'}), 400
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({'status': 'erro', 'mensagem': 'Nenhum dado enviado.'}), 400

    titulo = str(dados.get('titulo', '')).strip()
    descricao = str(dados.get('descricao', '')).strip()
    url_imagem = str(dados.get('url_imagem', '')).strip()
    data_publicacao = str(dados.get('data_publicacao', '')).strip()
    categoria = str(dados.get('categoria', '')).strip()

    if not all([titulo, descricao, url_imagem, data_publicacao, categoria]):
        return jsonify({'status': 'erro', 'mensagem': 'Todos os campos sao obrigatorios.'}), 400

    proibidos = [chr(60), chr(62), chr(34), chr(39)]
    padroes_xss = ('javascript:', 'onerror=', 'onload=', 'onclick=', 'onmouseover=')
    for campo in (titulo, descricao, categoria, url_imagem):
        if any(s in campo for s in proibidos) or any(p in campo.lower() for p in padroes_xss):
            return jsonify({'status': 'erro', 'mensagem': 'Entrada bloqueada por conter caracteres ou scripts nao permitidos.'}), 400

    if len(titulo) < 3 or len(titulo) > 150:
        return jsonify({'status': 'erro', 'mensagem': 'O titulo deve ter entre 3 e 150 caracteres.'}), 400
    if len(descricao) < 10:
        return jsonify({'status': 'erro', 'mensagem': 'A descricao deve ter pelo menos 10 caracteres.'}), 400
    if (not url_imagem.startswith('http://') and not url_imagem.startswith('https://')) or ' ' in url_imagem:
        return jsonify({'status': 'erro', 'mensagem': 'A URL da imagem deve comecar com http:// ou https:// sem espacos.'}), 400

    try:
        datetime.strptime(data_publicacao, '%Y-%m-%d')
    except ValueError:
        return jsonify({'status': 'erro', 'mensagem': 'Data de publicacao invalida.'}), 400

    titulo_seguro = html.escape(titulo, quote=True)
    descricao_segura = html.escape(descricao, quote=True)
    categoria_segura = html.escape(categoria, quote=True)

    try:
        novo_id = inserir_nova_foto(titulo_seguro, descricao_segura, url_imagem, data_publicacao, categoria_segura, session['usuario_id'])
        return jsonify({'status': 'sucesso', 'mensagem': 'Foto cadastrada com sucesso!', 'id_foto': novo_id}), 201
    except Exception:
        return jsonify({'status': 'erro', 'mensagem': 'Erro interno ao salvar foto no banco.'}), 500
