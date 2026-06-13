def test_criar_recurso_com_sucesso(client):
    response = client.post("/recursos", json={"nome": "Auditório Central", "tipo": "SALA", "capacidade": 150})
    assert response.status_code == 201
    assert response.json()["nome"] == "Auditório Central"