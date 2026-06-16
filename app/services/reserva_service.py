from sqlalchemy.orm import Session
from app.repositories.reserva_repository import ReservaRepository
from app.repositories.usuario_repository import UsuarioRepository
from app.repositories.recurso_repository import RecursoRepository
from app.schemas.reserva import ReservaCreate
from app.core.exceptions import ReservationConflictException, AccessDeniedException, TerminalStateException
from uuid import UUID
from fastapi import HTTPException

class ReservaService:
    def __init__(self, db: Session):
        self.reserva_repo = ReservaRepository(db)
        self.user_repo = UsuarioRepository(db)
        self.recurso_repo = RecursoRepository(db)

    def criar_reserva(self, schema: ReservaCreate):
        usuario = self.user_repo.get_by_id(schema.usuario_id)
        recurso = self.recurso_repo.get_by_id(schema.recurso_id)

        if not usuario or not recurso:
            raise HTTPException(status_code=404, detail="Usuário ou Recurso inexistente.")

        # RN-002: Alunos não podem reservar Laboratórios
        if recurso.tipo == "LABORATORIO" and usuario.cargo == "ALUNO":
            raise AccessDeniedException("Alunos não possuem permissão para reservar laboratórios.")

        # RN-001: Conflito de Horário
        conflito = self.reserva_repo.check_overlap(schema.recurso_id, schema.inicio, schema.fim)
        if conflito:
            raise ReservationConflictException(details={
                "conflicting_reservation_id": str(conflito.id),
                "period": {"start": conflito.inicio.isoformat(), "end": conflito.fim.isoformat()}
            })

        reserva = self.reserva_repo.create(schema)
        self.reserva_repo.log_audit("RESERVA", reserva.id, "CRIAR", {"status_inicial": reserva.status})
        return reserva

    def alterar_status(self, reserva_id: UUID, novo_status: str):
        reserva = self.reserva_repo.get_by_id(reserva_id)
        if not reserva:
            raise HTTPException(status_code=404, detail="Reserva não encontrada.")

        # RN-004: Impedir modificações em estados terminais
        if reserva.status in ["CANCELADA", "CONCLUIDA"]:
            raise TerminalStateException()

        status_antigo = reserva.status
        reserva_atualizada = self.reserva_repo.update_status(reserva, novo_status.upper())
        
        self.reserva_repo.log_audit(
            "RESERVA", 
            reserva.id, 
            "MUTACAO_STATUS", 
            {"de": status_antigo, "para": novo_status.upper()}
        )
        return reserva_atualizada

    def listar_reservas(self, skip: int, limit: int, user_id: UUID = None):
        return self.reserva_repo.list_paginated(skip, limit, user_id)