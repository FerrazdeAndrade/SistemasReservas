from sqlalchemy.orm import Session
from app.repositories.recurso_repository import RecursoRepository
from app.schemas.recurso import RecursoCreate

class RecursoService:
    def __init__(self, db: Session):
        self.repo = RecursoRepository(db)

    def criar_recurso(self, schema: RecursoCreate):
        return self.repo.create(schema)