# API de tarefas

> API REST de lista de tarefas em Flask, com PostgreSQL, Docker Compose, testes automatizados e CI no GitHub Actions.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)

## Funcionalidades

- CRUD completo de tarefas (criar, listar, detalhar, atualizar e remover)
- Filtro por status (`?concluida=true` ou `?concluida=false`)
- Validação dos campos com mensagens de erro em JSON
- Endpoint de saúde para monitoramento (`/health`)

## Tecnologias

- Python 3.12 · Flask · Flask-SQLAlchemy
- PostgreSQL 16 (SQLite nos testes)
- Docker e Docker Compose · Gunicorn
- pytest · GitHub Actions

## Como executar

Com Docker:

```bash
cp .env.example .env      # ajuste a senha do banco
docker compose up --build
```

A API fica em `http://localhost:5000`.

Sem Docker (usa SQLite local):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python wsgi.py
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | Verifica se a API está no ar |
| GET | `/tarefas` | Lista as tarefas (aceita `?concluida=true/false`) |
| POST | `/tarefas` | Cria uma tarefa |
| GET | `/tarefas/<id>` | Detalha uma tarefa |
| PATCH | `/tarefas/<id>` | Atualiza título, descrição ou status |
| DELETE | `/tarefas/<id>` | Remove uma tarefa |

Exemplo:

```bash
curl -X POST http://localhost:5000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Revisar PR", "descricao": "Ver os testes"}'
```

```json
{
  "id": 1,
  "titulo": "Revisar PR",
  "descricao": "Ver os testes",
  "concluida": false,
  "criada_em": "2026-12-11T14:00:00+00:00",
  "atualizada_em": "2026-12-11T14:00:00+00:00"
}
```

## Testes

```bash
pytest -v
```

## Estrutura

```
app/
  __init__.py     application factory
  models.py       modelo Tarefa
  routes.py       rotas e validação
tests/            testes com pytest
wsgi.py           ponto de entrada
Dockerfile
docker-compose.yml
```

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).

---

Feito por [Mike Martins](https://github.com/mikedmartins) · Fortaleza, CE
