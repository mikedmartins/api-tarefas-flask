def criar(client, **dados):
    dados.setdefault("titulo", "Estudar Flask")
    return client.post("/tarefas", json=dados)


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_cria_e_lista_tarefa(client):
    resp = criar(client, descricao="Ler a documentação")
    assert resp.status_code == 201
    tarefa = resp.get_json()
    assert tarefa["titulo"] == "Estudar Flask"
    assert tarefa["concluida"] is False

    lista = client.get("/tarefas").get_json()
    assert [t["id"] for t in lista] == [tarefa["id"]]


def test_titulo_obrigatorio(client):
    assert client.post("/tarefas", json={"descricao": "sem título"}).status_code == 422
    assert client.post("/tarefas", json={"titulo": "   "}).status_code == 422


def test_corpo_invalido(client):
    assert client.post("/tarefas", data="texto", content_type="text/plain").status_code == 400


def test_atualiza_tarefa(client):
    tarefa_id = criar(client).get_json()["id"]
    resp = client.patch(f"/tarefas/{tarefa_id}", json={"concluida": True})
    assert resp.status_code == 200
    assert resp.get_json()["concluida"] is True


def test_atualizacao_com_tipo_errado(client):
    tarefa_id = criar(client).get_json()["id"]
    assert client.patch(f"/tarefas/{tarefa_id}", json={"concluida": "sim"}).status_code == 422


def test_filtra_por_concluida(client):
    criar(client, titulo="A")
    feita = criar(client, titulo="B").get_json()["id"]
    client.patch(f"/tarefas/{feita}", json={"concluida": True})

    concluidas = client.get("/tarefas?concluida=true").get_json()
    pendentes = client.get("/tarefas?concluida=false").get_json()
    assert [t["titulo"] for t in concluidas] == ["B"]
    assert [t["titulo"] for t in pendentes] == ["A"]
    assert client.get("/tarefas?concluida=talvez").status_code == 400


def test_remove_tarefa(client):
    tarefa_id = criar(client).get_json()["id"]
    assert client.delete(f"/tarefas/{tarefa_id}").status_code == 204
    assert client.get(f"/tarefas/{tarefa_id}").status_code == 404


def test_tarefa_inexistente(client):
    assert client.get("/tarefas/999").status_code == 404
    assert client.patch("/tarefas/999", json={"titulo": "x"}).status_code == 404
    assert client.delete("/tarefas/999").status_code == 404
