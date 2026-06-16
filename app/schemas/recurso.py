from pydantic import BaseModel, ConfigDict
from uuid import UUID

class RecursoCreate(BaseModel):
    nome: str
    tipo: str
    capacidade: int

class RecursoResponse(BaseModel):
    id: UUID
    nome: str
    tipo: str
    capacidade: int

    # Configuração necessária para ler do banco de dados
    model_config = ConfigDict(from_attributes=True)