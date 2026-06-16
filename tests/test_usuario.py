import pytest

def test_criar_usuario_com_sucesso(client):
    """Testa a criação de um usuário com dados válidos (Deve retornar 201)"""
    payload = {
        "nome": "Carlos Camacho",
        "email": "carlos@example.com",
        "cargo": "ALUNO"
    }
    response = client.post("/usuarios", json=payload)
    assert response.status_code == 201
    dados_retornados = response.json()
    assert dados_retornados["nome"] == payload["nome"]
    assert dados_retornados["email"] == payload["email"]
    assert dados_retornados["cargo"] == payload["cargo"]
    assert "id" in dados_retornados

def test_criar_usuario_erro_validacao(client):
    """Testa o envio de dados incompletos (Deve retornar 422)"""
    payload_invalido = {
        "nome": "Incompleto",
        "cargo": "PROFESSOR"
    }
    response = client.post("/usuarios", json=payload_invalido)
    assert response.status_code == 422
    assert "detail" in response.json()

def test_listar_usuarios_com_sucesso(client):
    """Testa se a rota GET retorna a lista de usuários cadastrados (Deve retornar 200)"""
    payload = {
        "nome": "Carlos Camacho",
        "email": "carlos@example.com",
        "cargo": "ALUNO"
    }
    client.post("/usuarios", json=payload)
    
    response = client.get("/usuarios")
    assert response.status_code == 200
    
    dados_retornados = response.json()
    assert isinstance(dados_retornados, list)
    assert len(dados_retornados) > 0
    
    nomes_na_lista = [u["nome"] for u in dados_retornados]
    assert payload["nome"] in nomes_na_lista