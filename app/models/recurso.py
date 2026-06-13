import uuid
from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class RecursoModel(Base):
    __tablename__ = "recursos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String, nullable=False)
    tipo = Column(String, nullable=False)  # SALA, PROJETOR, LABORATORIO
    capacidade = Column(Integer, default=1, nullable=False)