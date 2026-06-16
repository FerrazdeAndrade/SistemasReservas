from sqlalchemy.orm import Session
from app.models.recurso import RecursoModel
from app.schemas.recurso import RecursoCreate
from uuid import UUID

class RecursoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, schema: RecursoCreate) -> RecursoModel:
        db_obj = RecursoModel(**schema.model_dump())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_id(self, recurso_id: UUID) -> RecursoModel:
        return self.db.query(RecursoModel).filter(RecursoModel.id == recurso_id).first()