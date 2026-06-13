from sqlalchemy.orm import Session
from app.models.usuario import UsuarioModel
from app.schemas.usuario import UsuarioCreate
from uuid import UUID

class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, schema: UsuarioCreate) -> UsuarioModel:
        db_obj = UsuarioModel(**schema.model_dump())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_id(self, user_id: UUID) -> UsuarioModel:
        return self.db.query(UsuarioModel).filter(UsuarioModel.id == user_id).first()