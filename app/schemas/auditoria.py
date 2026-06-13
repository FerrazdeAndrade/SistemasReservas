from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import Optional, Dict, Any

class AuditoriaResponse(BaseModel):
    id: int
    entidade: str
    entidade_id: UUID
    acao: str
    detalhes: Optional[Dict[str, Any]]
    criado_em: datetime

    class Config:
        from_attributes = True