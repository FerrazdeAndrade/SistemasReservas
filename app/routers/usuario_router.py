from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.services.usuario_service import UsuarioService
from app.models.usuario import Usuario

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

@router.post("", response_model=UsuarioResponse, status_code=201)
def criar(payload: UsuarioCreate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.criar_usuario(payload)

# Rota GET corrigida: Busca direto pelo banco de dados
@router.get("", response_model=list[UsuarioResponse])
def listar(db: Session = Depends(get_db)):
    return db.query(Usuario).all()