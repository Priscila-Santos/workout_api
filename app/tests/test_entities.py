import pytest

@pytest.mark.asyncio
async def test_cria_categoria_e_centro(client):
    # Cria categoria
    cat_payload = {"uuid": "uuid-cat-1", "nome": "RX"}
    res_cat = await client.post("/categoria", json=cat_payload)
    assert res_cat.status_code == 200
    cat = res_cat.json()
    assert cat["nome"] == "RX"
    assert isinstance(cat["pk_id"], int)

    # Cria centro de treinamento
    center_payload = {
        "id": "uuid-center-1",
        "nome": "CrossFit Bahia",
        "endereco": "Av. Principal, 123",
        "proprietario": "João Silva"
    }
    res_center = await client.post("/centro_treinamento", json=center_payload)
    assert res_center.status_code == 200
    center = res_center.json()
    assert center["nome"] == "CrossFit Bahia"
    assert isinstance(center["pk_id"], int)


@pytest.mark.asyncio
async def test_cria_e_lista_atleta(client):
    # Primeiro, criar categoria e centro para chave estrangeira
    res_cat = await client.post("/categoria", json={"uuid": "u-cat-2", "nome": "FJ"})
    res_center = await client.post("/centro_treinamento", json={
        "id": "u-center-2",
        "nome": "Pitbull Training",
        "endereco": "Rua B, 456",
        "proprietario": "Maria Souza"
    })
    cat_id = res_cat.json()["pk_id"]
    center_id = res_center.json()["pk_id"]

    # Cria atleta
    athlete_payload = {
        "id": "u-ath-1",
        "nome": "Ana Silva",
        "cpf": "11122233344",
        "idade": 28,
        "peso": 65.0,
        "altura": 1.70,
        "sexo": "F",
        "centro_treinamento_id": center_id,
        "categoria_id": cat_id
    }
    res_ath = await client.post("/athletes", json=athlete_payload)
    assert res_ath.status_code == 200
    atleta = res_ath.json()
    # Resposta customizada: somente nome + objetos relacionados
    assert atleta["nome"] == "Ana Silva"
    assert atleta["centro_treinamento"]["nome"] == "Pitbull Training"
    assert atleta["categoria"]["nome"] == "FJ"

    # Listagem sem filtros
    res_list = await client.get("/athletes")
    assert res_list.status_code == 200
    body = res_list.json()
    # estrutura de paginação do fastapi-pagination
    assert "items" in body and isinstance(body["items"], list)
    assert len(body["items"]) >= 1

    # Filtro por nome (parcial)
    res_f1 = await client.get("/athletes", params={"nome": "Ana"})
    assert res_f1.status_code == 200
    assert any(item["nome"] == "Ana Silva" for item in res_f1.json()["items"])

    # Filtro por cpf exato
    res_f2 = await client.get("/athletes", params={"cpf": "11122233344"})
    assert res_f2.status_code == 200
    assert len(res_f2.json()["items"]) == 1

    # Filtro por cpf inexistente
    res_f3 = await client.get("/athletes", params={"cpf": "00000000000"})
    assert res_f3.status_code == 200
    assert res_f3.json()["items"] == []


@pytest.mark.asyncio
async def test_duplicata_cpf_trata_integrity_error(client):
    # Garantir categoria e centro
    res_cat = await client.post("/categoria", json={"uuid": "u-cat-3", "nome": "GS"})
    res_center = await client.post("/centro_treinamento", json={
        "id": "u-center-3",
        "nome": "Spartan Gym",
        "endereco": "Rua C, 789",
        "proprietario": "Paulo Lima"
    })

    cat_id = res_cat.json()["pk_id"]
    center_id = res_center.json()["pk_id"]

    payload = {
        "id": "u-ath-dup",
        "nome": "Carlos Lima",
        "cpf": "55566677788",
        "idade": 35,
        "peso": 80.0,
        "altura": 1.85,
        "sexo": "M",
        "centro_treinamento_id": center_id,
        "categoria_id": cat_id
    }

    # Primeiro cadastro OK
    ok = await client.post("/athletes", json=payload)
    assert ok.status_code == 200

    # Tenta duplicar CPF
    dup = await client.post("/athletes", json=payload)
    assert dup.status_code == 303
    detail = dup.json().get("detail", "")
    assert "Já existe um atleta cadastrado com o cpf" in detail