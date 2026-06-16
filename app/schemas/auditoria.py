from pydantic import BaseModel, ConfigDict
from datetime import datetime
from uuid import UUID

class AuditoriaResponse(BaseModel):
    id: UUID
    reserva_id: UUID
    usuario_id: UUID
    acao: str
    data_hora: datetime

    # ADICIONE ESTA LINHA AQUI DENTRO:
    model_config = ConfigDict(from_attributes=True)