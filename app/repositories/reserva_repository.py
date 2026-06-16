from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.models.reserva import ReservaModel
from app.models.auditoria import AuditoriaModel
from app.schemas.reserva import ReservaCreate
from uuid import UUID
from datetime import datetime

class ReservaRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, schema: ReservaCreate) -> ReservaModel:
        db_obj = ReservaModel(**schema.model_dump())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_id(self, reserva_id: UUID) -> ReservaModel:
        return self.db.query(ReservaModel).filter(ReservaModel.id == reserva_id).first()

    def check_overlap(self, recurso_id: UUID, inicio: datetime, fim: datetime) -> ReservaModel:
        return self.db.query(ReservaModel).filter(
            ReservaModel.recurso_id == recurso_id,
            ReservaModel.status.in_(["SOLICITADA", "CONFIRMADA"]),
            or_(
                and_(ReservaModel.inicio <= inicio, ReservaModel.fim > inicio),
                and_(ReservaModel.inicio < fim, ReservaModel.fim >= fim),
                and_(ReservaModel.inicio >= inicio, ReservaModel.fim <= fim)
            )
        ).first()

    def update_status(self, db_obj: ReservaModel, novo_status: str) -> ReservaModel:
        db_obj.status = novo_status
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def list_paginated(self, skip: int, limit: int, user_id: UUID = None):
        query = self.db.query(ReservaModel)
        if user_id:
            query = query.filter(ReservaModel.usuario_id == user_id)
        return query.offset(skip).limit(limit).all()

    def log_audit(self, entidade: str, entidade_id: UUID, acao: str, detalhes: dict = None):
        log = AuditoriaModel(entidade=entidade, entidade_id=entidade_id, acao=acao, detalhes=detalhes)
        self.db.add(log)
        self.db.commit()