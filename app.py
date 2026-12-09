import mimetypes
import time
from collections import defaultdict
from threading import Lock
from flask import Flask, g, jsonify, request
from config import CHAVE_SECRETA
from controllers.foto_controller import foto_bp
from controllers.usuario_controller import usuario_bp

mimetypes.add_type('text/css', '.css')
mimetypes.add_type('application/javascript', '.js')

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
app.secret_key = CHAVE_SECRETA

app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

LIMITE_REQUISICOES = 30
JANELA_TEMPO = 60
historico_requisicoes = defaultdict(list)
trava_rate_limit = Lock()


@app.before_request
def verificar_rate_limit():
    if request.path.startswith('/static/'):
        return None
    ip = request.headers.get('X-Forwarded-For', request.remote_addr or '127.0.0.1').split(',')[0].strip()
    agora = time.time()
    with trava_rate_limit:
        validas = [t for t in historico_requisicoes[ip] if agora - t < JANELA_TEMPO]
        if len(validas) >= LIMITE_REQUISICOES:
            historico_requisicoes[ip] = validas
            resp = jsonify({'status': 'erro', 'codigo': 429, 'mensagem': 'Limite de requisicoes excedido. Tente novamente em instantes.'})
            resp.status_code = 429
            resp.headers['Retry-After'] = str(JANELA_TEMPO)
            return resp
        validas.append(agora)
        historico_requisicoes[ip] = validas


@app.after_request
def cabecalhos_seguranca(resp):
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['X-Frame-Options'] = 'DENY'
    resp.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    return resp


@app.errorhandler(404)
def erro_404(erro):
    return jsonify({'status': 'erro', 'codigo': 404, 'mensagem': 'Recurso ou rota nao encontrada.'}), 404


@app.errorhandler(405)
def erro_405(erro):
    return jsonify({'status': 'erro', 'codigo': 405, 'mensagem': 'Metodo HTTP nao permitido para esta rota.'}), 405


@app.errorhandler(500)
def erro_500(erro):
    return jsonify({'status': 'erro', 'codigo': 500, 'mensagem': 'Erro interno inesperado no servidor.'}), 500


app.register_blueprint(foto_bp)
app.register_blueprint(usuario_bp)


@app.teardown_request
def fechar_banco(erro):
    if 'conexao_banco' in g:
        conexao = g.conexao_banco
        if conexao.is_connected():
            conexao.close()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
