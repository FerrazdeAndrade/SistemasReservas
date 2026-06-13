from datetime import datetime, timezone

def test_erro_regra_negocio_aluno_em_laboratorio(client):
    # Criar um aluno
    user_res = client.post("/usuarios", json={"nome": "Esequias", "email": "eseq@univassouras.com", "cargo": "ALUNO"})
    user_id = user_res.json()["id"]

    # Criar um laboratório
    rec_res = client.post("/recursos", json={"nome": "Lab de Redes", "tipo": "LABORATORIO", "capacidade": 30})
    rec_id = rec_res.json()["id"]

    # Tentar reservar
    from datetime import datetime, timedelta, timezone

# Tentar reservar usando o timezone explícito (UTC)
    inicio = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
    fim = (datetime.now(timezone.utc) + timedelta(days=1, hours=2)).isoformat()
    

    response = client.post("/reservas", json={
        "usuario_id": user_id,
        "recurso_id": rec_id,
        "inicio": inicio,
        "fim": fim
    })
    
    assert response.status_code == 403
    assert response.json()["detail"]["error"] == "ACCESS_DENIED"