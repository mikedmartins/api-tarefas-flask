from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def agora() -> datetime:
    return datetime.now(timezone.utc)


class Tarefa(db.Model):
    __tablename__ = "tarefas"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descricao = db.Column(db.Text, nullable=False, default="")
    concluida = db.Column(db.Boolean, nullable=False, default=False)
    criada_em = db.Column(db.DateTime(timezone=True), nullable=False, default=agora)
    atualizada_em = db.Column(db.DateTime(timezone=True), nullable=False, default=agora, onupdate=agora)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "concluida": self.concluida,
            "criada_em": self.criada_em.isoformat(),
            "atualizada_em": self.atualizada_em.isoformat(),
        }
