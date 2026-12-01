from datetime import datetime
from flask import Blueprint, jsonify, render_template, request, session
from models.foto_model import (
    listar_todas_fotos,
    listar_fotos_por_usuario,
    inserir_nova_foto
)

foto_bp = Blueprint('foto', __name__)


@foto_bp.route('/', methods=['GET'])
def pagina_inicial():
    return render_template('index.html')


@foto_bp.route('/api/fotos', methods=['GET'])
def buscar_fotos():
    try:
        fotos = listar_todas_fotos()
        return jsonify({
            'status': 'sucesso',
            'total': len(fotos),
            'dados': fotos
        }), 200
    except Exception as erro:
        return jsonify({
            'status': 'erro',
            'mensagem': f'Falha ao consultar fotos: {str(erro)}'
        }), 500


@foto_bp.route('/api/usuarios/<int:usuario_id>/fotos', methods=['GET'])
def buscar_fotos_por_usuario(usuario_id):
    try:
        fotos = listar_fotos_por_usuario(usuario_id)
        return jsonify({
            'status': 'sucesso',
            'usuario_id': usuario_id,
            'total': len(fotos),
            'dados': fotos
        }), 200
    except Exception as erro:
        return jsonify({
            'status': 'erro',
            'mensagem': f'Falha ao consultar fotos do usuário: {str(erro)}'
        }), 500


@foto_bp.route('/api/fotos', methods=['POST'])
def cadastrar_foto():
    if 'usuario_id' not in session:
        return jsonify({
            'status': 'erro',
            'mensagem': 'Acesso negado. Faça login para cadastrar novas fotos.'
        }), 401

    if not request.is_json:
        return jsonify({
            'status': 'erro',
            'mensagem': 'Envie os dados da foto em formato JSON.'
        }), 400

    dados = request.get_json()
    if not dados:
        return jsonify({
            'status': 'erro',
            'mensagem': 'Nenhum dado enviado.'
        }), 400

    titulo = str(dados.get('titulo', '')).strip()
    descricao = str(dados.get('descricao', '')).strip()
    url_imagem = str(dados.get('url_imagem', '')).strip()
    data_publicacao = str(dados.get('data_publicacao', '')).strip()
    categoria = str(dados.get('categoria', '')).strip()

    if titulo == '' or descricao == '' or url_imagem == '' or data_publicacao == '' or categoria == '':
        return jsonify({
            'status': 'erro',
            'mensagem': 'Todos os campos são obrigatórios.'
        }), 400

    proibidos = ['<', '>', '"']
    for simbolo in proibidos:
        if simbolo in titulo or simbolo in descricao or simbolo in categoria or simbolo in url_imagem:
            return jsonify({
                'status': 'erro',
                'mensagem': 'Caracteres especiais (<, > ou aspas duplas) não são permitidos.'
            }), 400

    if len(titulo) < 3 or len(titulo) > 150:
        return jsonify({
            'status': 'erro',
            'mensagem': 'O título deve ter entre 3 e 150 caracteres.'
        }), 400

    if len(descricao) < 10:
        return jsonify({
            'status': 'erro',
            'mensagem': 'A descrição deve ter pelo menos 10 caracteres.'
        }), 400

    if not url_imagem.startswith('http://') and not url_imagem.startswith('https://'):
        return jsonify({
            'status': 'erro',
            'mensagem': 'A URL da imagem deve começar com http:// ou https://.'
        }), 400

    try:
        datetime.strptime(data_publicacao, '%Y-%m-%d')
    except ValueError:
        return jsonify({
            'status': 'erro',
            'mensagem': 'Data de publicação inválida.'
        }), 400

    try:
        usuario_id = session['usuario_id']
        novo_id = inserir_nova_foto(
            titulo,
            descricao,
            url_imagem,
            data_publicacao,
            categoria,
            usuario_id
        )
        return jsonify({
            'status': 'sucesso',
            'mensagem': 'Foto cadastrada com sucesso!',
            'id_foto': novo_id
        }), 201
    except Exception as erro:
        return jsonify({
            'status': 'erro',
            'mensagem': f'Erro ao salvar foto no banco: {str(erro)}'
        }), 500
