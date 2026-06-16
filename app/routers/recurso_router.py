from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.recurso import RecursoCreate, RecursoResponse  # Seu schema de recurso
from app.services.recurso_service import RecursoService        # Seu service de recurso

router = APIRouter(prefix="/recursos", tags=["Recursos"])

@router.post("", response_model=RecursoResponse, status_code=201)
def criar(payload: RecursoCreate, db: Session = Depends(get_db)):
    service = RecursoService(db)
    return service.criar_recurso(payload)