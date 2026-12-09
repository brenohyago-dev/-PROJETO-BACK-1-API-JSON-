function escaparHTML(texto) {
    if (texto === null || texto === undefined) return '';
    return String(texto)
        .replace(/&/g, '&amp;')
        .replace(new RegExp(String.fromCharCode(60), 'g'), '&lt;')
        .replace(new RegExp(String.fromCharCode(62), 'g'), '&gt;')
        .replace(new RegExp(String.fromCharCode(34), 'g'), '&quot;')
        .replace(new RegExp(String.fromCharCode(39), 'g'), '&#39;');
}

async function verificarLogin() {
    let resposta = await fetch('/api/login');
    let resultado = await resposta.json();
    if (resultado.logado == true) {
        document.getElementById('area-login').style.display = 'none';
        document.getElementById('area-logado').style.display = 'block';
        document.getElementById('nome-usuario-logado').innerText = resultado.usuario.nome + ' (' + resultado.usuario.cargo + ')';
    } else {
        document.getElementById('area-login').style.display = 'block';
        document.getElementById('area-logado').style.display = 'none';
        document.getElementById('painel-cadastro').style.display = 'none';
    }
}

async function fazerLogin() {
    let email = document.getElementById('campo-email').value;
    let senha = document.getElementById('campo-senha').value;
    let aviso = document.getElementById('aviso-login');
    try {
        let resposta = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: email, senha: senha })
        });
        let resultado = await resposta.json();
        if (resposta.status == 200) {
            aviso.innerText = '';
            document.getElementById('campo-email').value = '';
            document.getElementById('campo-senha').value = '';
            verificarLogin();
        } else {
            aviso.innerText = resultado.mensagem;
            aviso.style.color = '#ff7b66';
        }
    } catch (erro) {
        aviso.innerText = 'Erro ao conectar com o servidor.';
        aviso.style.color = '#ff7b66';
    }
}

async function sair() {
    await fetch('/api/login', { method: 'DELETE' });
    verificarLogin();
}

function mostrarFormulario() {
    let painel = document.getElementById('painel-cadastro');
    document.getElementById('aviso-cadastro').innerText = '';
    painel.style.display = (painel.style.display == 'none') ? 'block' : 'none';
}

async function salvarFoto() {
    let dadosFoto = {
        titulo: document.getElementById('campo-titulo').value,
        categoria: document.getElementById('campo-categoria').value,
        data_publicacao: document.getElementById('campo-data').value,
        url_imagem: document.getElementById('campo-url').value,
        descricao: document.getElementById('campo-descricao').value
    };
    let aviso = document.getElementById('aviso-cadastro');
    try {
        let resposta = await fetch('/api/fotos', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dadosFoto)
        });
        let resultado = await resposta.json();
        if (resposta.status == 201) {
            aviso.innerText = resultado.mensagem;
            aviso.style.color = '#4ade80';
            document.getElementById('campo-titulo').value = '';
            document.getElementById('campo-data').value = '';
            document.getElementById('campo-url').value = '';
            document.getElementById('campo-descricao').value = '';
            carregarFotos('/api/fotos');
        } else {
            aviso.innerText = resultado.mensagem;
            aviso.style.color = '#ff7b66';
        }
    } catch (erro) {
        aviso.innerText = 'Erro ao salvar a foto.';
        aviso.style.color = '#ff7b66';
    }
}

async function carregarFotos(rota) {
    let galeria = document.getElementById('galeria-grid');
    let status = document.getElementById('status-message');
    status.style.display = 'block';
    status.innerText = 'Buscando registros na API...';
    galeria.innerHTML = '';
    try {
        let resposta = await fetch(rota);
        let resultado = await resposta.json();
        let fotos = resultado.dados;
        if (fotos.length == 0) {
            status.innerText = 'Nenhuma captura espacial encontrada.';
            return;
        }
        status.style.display = 'none';
        for (let i = 0; i < fotos.length; i++) {
            let foto = fotos[i];
            galeria.innerHTML += 
                <article class="foto-card">
                    <img src="${escaparHTML(foto.url_imagem)}" alt="${escaparHTML(foto.titulo)}">
                    <div class="card-body">
                        <div class="card-meta">
                            <span>${escaparHTML(foto.categoria)}</span>
                            <span>${escaparHTML(foto.data_publicacao)}</span>
                        </div>
                        <h2 class="card-title">${escaparHTML(foto.titulo)}</h2>
                        <p class="card-desc">${escaparHTML(foto.descricao)}</p>
                        <div class="card-footer">
                            <strong>Pesquisador:</strong> ${escaparHTML(foto.autor_nome)} (${escaparHTML(foto.autor_cargo)})
                        </div>
                    </div>
                </article>
            ;
        }
    } catch (erro) {
        status.style.display = 'block';
        status.innerText = 'Falha na comunicacao com o servidor.';
    }
}

verificarLogin();
carregarFotos('/api/fotos');
