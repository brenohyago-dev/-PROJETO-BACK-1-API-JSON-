import hashlib
from flask import Blueprint, jsonify, request, session
from models.usuario_model import autenticar_usuario

usuario_bp = Blueprint('usuario', __name__)


@usuario_bp.route('/api/login', methods=['POST'])
def realizar_login():
    if not request.is_json:
        return jsonify({'status': 'erro', 'mensagem': 'Envie os dados em formato JSON.'}), 400

    dados = request.get_json()
    if not dados:
        return jsonify({'status': 'erro', 'mensagem': 'Nenhum dado enviado.'}), 400

    email = str(dados.get('email', '')).strip()
    senha = str(dados.get('senha', '')).strip()

    if email == '' or senha == '':
        return jsonify({'status': 'erro', 'mensagem': 'Preencha o e-mail e a senha.'}), 400

    if '@' not in email or '.' not in email:
        return jsonify({'status': 'erro', 'mensagem': 'Formato de e-mail inválido.'}), 400

    try:
        senha_hash = hashlib.sha256(senha.encode('utf-8')).hexdigest()
        usuario = autenticar_usuario(email, senha_hash)

        if usuario is None:
            return jsonify({'status': 'erro', 'mensagem': 'E-mail ou senha incorretos.'}), 401

        session['usuario_id'] = usuario['id']
        session['usuario_nome'] = usuario['nome']
        session['usuario_cargo'] = usuario['cargo']

        return jsonify({
            'status': 'sucesso',
            'mensagem': 'Login realizado com sucesso.',
            'usuario': usuario
        }), 200
    except Exception as erro:
        return jsonify({'status': 'erro', 'mensagem': f'Erro ao realizar login: {str(erro)}'}), 500


@usuario_bp.route('/api/login', methods=['GET'])
def verificar_sessao():
    if 'usuario_id' in session:
        return jsonify({
            'status': 'sucesso',
            'logado': True,
            'usuario': {
                'id': session['usuario_id'],
                'nome': session['usuario_nome'],
                'cargo': session['usuario_cargo']
            }
        }), 200
    else:
        return jsonify({'status': 'sucesso', 'logado': False}), 200


@usuario_bp.route('/api/login', methods=['DELETE'])
def encerrar_sessao():
    session.clear()
    return jsonify({'status': 'sucesso', 'mensagem': 'Sessão encerrada com sucesso.'}), 200
