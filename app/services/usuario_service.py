from sqlalchemy.orm import Session
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.usuario import UsuarioCreate

class UsuarioService:
    def __init__(self, db: Session):
        self.repo = UsuarioRepository(db)

    def criar_usuario(self, schema: UsuarioCreate):
        return self.repo.create(schema)