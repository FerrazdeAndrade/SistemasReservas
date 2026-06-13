from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.services.usuario_service import UsuarioService

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

@router.post("", response_model=UsuarioResponse, status_code=201)
def criar(payload: UsuarioCreate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.criar_usuario(payload)