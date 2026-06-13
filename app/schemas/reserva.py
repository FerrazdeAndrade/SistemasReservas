from pydantic import BaseModel, model_validator
from datetime import datetime, timezone
from uuid import UUID
from typing import Optional

class ReservaBase(BaseModel):
    usuario_id: UUID
    recurso_id: UUID
    inicio: datetime
    fim: datetime

class ReservaCreate(ReservaBase):
    @model_validator(mode='after')
    def verificar_regras_temporais(self) -> 'ReservaCreate':
        if self.inicio >= self.fim:
            raise ValueError("A data de término precisa ser posterior à data de início.")
        if self.inicio < datetime.now(timezone.utc):
            raise ValueError("Não é possível criar reservas para horários passados.")
        
        duracao = self.fim - self.inicio
        if duracao.total_seconds() > 14400:  # 4 horas em segundos
            raise ValueError("A reserva não pode exceder o limite de 4 horas.")
        return self

class StatusUpdate(BaseModel):
    status: str

class ReservaResponse(ReservaBase):
    id: UUID
    status: str

    class Config:
        from_attributes = True