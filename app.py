from flask import Flask, g
from config import CHAVE_SECRETA
from controllers.foto_controller import foto_bp
from controllers.usuario_controller import usuario_bp

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
app.secret_key = CHAVE_SECRETA

app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

app.register_blueprint(foto_bp)
app.register_blueprint(usuario_bp)


@app.teardown_request
def fechar_banco(erro):
    if 'conexao_banco' in g:
        conexao = g.conexao_banco
        if conexao.is_connected():
            conexao.close()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
