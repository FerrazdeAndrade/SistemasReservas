from pydantic import BaseModel, ConfigDict
from datetime import datetime
from uuid import UUID

class ReservaCreate(BaseModel):
    usuario_id: UUID
    recurso_id: UUID
    inicio: datetime
    fim: datetime

class StatusUpdate(BaseModel):
    status: str

class ReservaResponse(BaseModel):
    id: UUID
    usuario_id: UUID
    recurso_id: UUID
    inicio: datetime
    fim: datetime
    status: str

    # Proteção contra o erro 500 ao retornar dados do banco
    model_config = ConfigDict(from_attributes=True)