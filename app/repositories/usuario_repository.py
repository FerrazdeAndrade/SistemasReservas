from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate
from uuid import UUID

class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, schema: UsuarioCreate) -> Usuario:
        db_obj = Usuario(**schema.model_dump())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_id(self, user_id: UUID) -> Usuario:
        return self.db.query(Usuario).filter(Usuario.id == user_id).first()