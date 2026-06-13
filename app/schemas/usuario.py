from pydantic import BaseModel, EmailStr, Field
from uuid import UUID

class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr
    cargo: str = Field(..., description="Cargos aceitos: ALUNO, PROFESSOR")

class UsuarioCreate(UsuarioBase):
    pass

class UsuarioResponse(UsuarioBase):
    id: UUID

    class Config:
        from_attributes = True