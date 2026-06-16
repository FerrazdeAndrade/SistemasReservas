from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.reserva import ReservaCreate, ReservaResponse, StatusUpdate
from app.services.reserva_service import ReservaService
from uuid import UUID
from typing import Optional

router = APIRouter(prefix="/reservas", tags=["Reservas"])

@router.post("", response_model=ReservaResponse, status_code=201)
def criar(payload: ReservaCreate, db: Session = Depends(get_db)):
    service = ReservaService(db)
    return service.criar_reserva(payload)

@router.patch("/{reserva_id}/status", response_model=ReservaResponse)
def mudar_estado(reserva_id: UUID, payload: StatusUpdate, db: Session = Depends(get_db)):
    service = ReservaService(db)
    return service.alterar_status(reserva_id, payload.status)

@router.get("", response_model=list[ReservaResponse])
def listar(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    usuario_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db)
):
    service = ReservaService(db)
    return service.listar_reservas(skip, limit, usuario_id)