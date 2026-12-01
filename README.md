# Projeto Web API - Galeria NASA (Projeto 2)

Continuação do Projeto 1 da disciplina de Programação Web Back-End, adicionando autenticação por sessão, controle de permissão, inserção de registros, validação de entrada e segurança web sobre a arquitetura **MVC (Flask + MySQL)**.

## Rotas REST da API
GET /api/fotos: Lista todas as capturas espaciais.
GET /api/usuarios/<id>/fotos: Filtra capturas por pesquisador.
POST /api/fotos: Insere uma nova foto (restrito a usuários logados).
POST /api/login: Autentica o pesquisador e inicia a sessão.
GET /api/login: Verifica se há sessão ativa.
DELETE /api/login: Encerra a sessão (logout).

## Credenciais de Teste
**E-mail:** carl.sagan@nasa.gov | **Senha:** 123456
**E-mail:** katherine.j@nasa.gov | **Senha:** 123456

## Como Executar
Atualize o banco de dados no container Docker:
   
bash
   docker start mysql-projeto
   docker exec -i mysql-projeto mysql -uroot -prootpassword < database.sql
