import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Pegamos a URL do banco (adicionamos o fallback padrão com a query de encoding caso não use variáveis de ambiente)
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:password123@localhost:5499/reserva_db?client_encoding=utf8"
)

# 2. Criamos o engine passando os argumentos de conexão que forçam o UTF-8 no driver psycopg2
engine = create_engine(
    DATABASE_URL,
    connect_args={"options": "-c client_encoding=utf8"}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()