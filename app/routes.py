from flask import Blueprint, abort, jsonify, make_response, request

from .models import Tarefa, db

bp = Blueprint("tarefas", __name__)


def erro(mensagem: str, status: int):
    return jsonify({"erro": mensagem}), status


def falhar(mensagem: str, status: int):
    """Interrompe a requisição com uma resposta de erro em JSON."""
    abort(make_response(*erro(mensagem, status)))


def ler_json() -> dict:
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        falhar("Envie um corpo JSON válido.", 400)
    return dados


def validar(dados: dict, parcial: bool = False) -> dict:
    campos = {}
    if "titulo" in dados or not parcial:
        titulo = dados.get("titulo")
        if not isinstance(titulo, str) or not titulo.strip():
            falhar("O campo 'titulo' é obrigatório e deve ser texto.", 422)
        if len(titulo) > 200:
            falhar("O campo 'titulo' aceita no máximo 200 caracteres.", 422)
        campos["titulo"] = titulo.strip()
    if "descricao" in dados:
        if not isinstance(dados["descricao"], str):
            falhar("O campo 'descricao' deve ser texto.", 422)
        campos["descricao"] = dados["descricao"]
    if "concluida" in dados:
        if not isinstance(dados["concluida"], bool):
            falhar("O campo 'concluida' deve ser true ou false.", 422)
        campos["concluida"] = dados["concluida"]
    return campos


def buscar(tarefa_id: int) -> Tarefa:
    tarefa = db.session.get(Tarefa, tarefa_id)
    if tarefa is None:
        falhar("Tarefa não encontrada.", 404)
    return tarefa


@bp.get("/health")
def health():
    return jsonify({"status": "ok"})


@bp.get("/tarefas")
def listar():
    consulta = Tarefa.query.order_by(Tarefa.id)
    filtro = request.args.get("concluida")
    if filtro is not None:
        if filtro.lower() not in ("true", "false"):
            return erro("Use concluida=true ou concluida=false.", 400)
        consulta = consulta.filter_by(concluida=filtro.lower() == "true")
    return jsonify([t.to_dict() for t in consulta.all()])


@bp.post("/tarefas")
def criar():
    tarefa = Tarefa(**validar(ler_json()))
    db.session.add(tarefa)
    db.session.commit()
    return jsonify(tarefa.to_dict()), 201


@bp.get("/tarefas/<int:tarefa_id>")
def detalhar(tarefa_id: int):
    return jsonify(buscar(tarefa_id).to_dict())


@bp.patch("/tarefas/<int:tarefa_id>")
def atualizar(tarefa_id: int):
    tarefa = buscar(tarefa_id)
    for campo, valor in validar(ler_json(), parcial=True).items():
        setattr(tarefa, campo, valor)
    db.session.commit()
    return jsonify(tarefa.to_dict())


@bp.delete("/tarefas/<int:tarefa_id>")
def remover(tarefa_id: int):
    db.session.delete(buscar(tarefa_id))
    db.session.commit()
    return "", 204
