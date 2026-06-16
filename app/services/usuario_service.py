from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate

class UsuarioService:
    def __init__(self, db: Session):
        self.db = db

    def criar_usuario(self, payload: UsuarioCreate) -> Usuario:
        # Cria a instância usando o modelo correto 'Usuario'
        novo_usuario = Usuario(
            nome=payload.nome,
            email=payload.email,
            cargo=payload.cargo
        )
        self.db.add(novo_usuario)
        self.db.commit()
        self.db.refresh(novo_usuario)
        return novo_usuario  # Retorna o modelo que o response_model precisa ler