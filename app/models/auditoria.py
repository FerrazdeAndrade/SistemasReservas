from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from app.core.database import Base

class AuditoriaModel(Base):
    __tablename__ = "auditorias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    entidade = Column(String, nullable=False)
    entidade_id = Column(UUID(as_uuid=True), nullable=False)
    acao = Column(String, nullable=False)
    detalhes = Column(JSON, nullable=True)
    criado_em = Column(DateTime, default=datetime.utcnow, nullable=False)