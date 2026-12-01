SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS nasa_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE nasa_db;

DROP TABLE IF EXISTS fotos;
DROP TABLE IF EXISTS usuarios;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    senha VARCHAR(64) NOT NULL,
    cargo VARCHAR(100) DEFAULT 'Pesquisador NASA',
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE fotos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT,
    url_imagem VARCHAR(500) NOT NULL,
    data_publicacao DATE NOT NULL,
    categoria VARCHAR(80) DEFAULT 'Espaço Profundo',
    usuario_id INT NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_foto_usuario FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
);

INSERT INTO usuarios (nome, email, senha, cargo) VALUES
('Dr. Carl Sagan', 'carl.sagan@nasa.gov', SHA2('123456', 256), 'Astrofísico'),
('Dra. Katherine Johnson', 'katherine.j@nasa.gov', SHA2('123456', 256), 'Matemática Espacial');

INSERT INTO fotos (titulo, descricao, url_imagem, data_publicacao, categoria, usuario_id) VALUES
(
    'Pilares da Criação',
    'Imagem icônica capturada pelo Telescópio Espacial Hubble na Nebulosa da Águia, revelando berçários estelares de gás e poeira cósmica.',
    'https://images-assets.nasa.gov/image/PIA18906/PIA18906~orig.jpg',
    '2023-05-12',
    'Nebulosas',
    1
),
(
    'Superfície de Marte - Cratera Jezero',
    'Registro panorâmico enviado pelo rover Perseverance explorando antigos leitos fluviais no planeta vermelho.',
    'https://images-assets.nasa.gov/image/PIA24428/PIA24428~orig.jpg',
    '2024-02-18',
    'Exploração Planetária',
    2
),
(
    'Galáxia de Andrômeda (M31)',
    'A grande galáxia espiral mais próxima da Via Láctea, observada em alta definição pelo telescópio espacial.',
    'https://images-assets.nasa.gov/image/PIA15416/PIA15416~orig.jpg',
    '2024-08-22',
    'Galáxias',
    1
),
(
    'Terra Vista da Lua (Earthrise)',
    'Fotografia histórica registrada durante a missão Apollo 8 mostrando o nascer da Terra sobre o horizonte lunar.',
    'https://images-assets.nasa.gov/image/as08-14-2383/as08-14-2383~orig.jpg',
    '1968-12-24',
    'Missões Apollo',
    2
);
