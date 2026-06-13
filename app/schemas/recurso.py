from pydantic import BaseModel, Field
from uuid import UUID

class RecursoBase(BaseModel):
    nome: str
    tipo: str = Field(..., description="Tipos aceitos: SALA, PROJETOR, LABORATORIO")
    capacidade: int = Field(default=1, ge=1)

class RecursoCreate(RecursoBase):
    pass

class RecursoResponse(RecursoBase):
    id: UUID

    class Config:
        from_attributes = True