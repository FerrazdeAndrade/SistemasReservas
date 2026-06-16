from pydantic import BaseModel, ConfigDict
from uuid import UUID

class UsuarioCreate(BaseModel):
    nome: str
    email: str
    cargo: str

class UsuarioResponse(BaseModel):
    id: UUID
    nome: str
    email: str
    cargo: str

    # Configuração correta para o Pydantic V2 conversar com o SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
        