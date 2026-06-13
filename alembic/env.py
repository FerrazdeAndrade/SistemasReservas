import os
from logging.config import fileConfig
from sqlalchemy import engine_from_config, create_engine
from sqlalchemy import pool
from alembic import context

# Importações dos seus modelos para o Auto-Generate funcionar
from app.core.database import Base
from app.models.usuario import UsuarioModel
from app.models.recurso import RecursoModel
from app.models.reserva import ReservaModel
from app.models.auditoria import AuditoriaModel

# Configuração do Alembic
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    # Prioriza a variável de ambiente do Docker, senão usa o arquivo .ini
    url = os.getenv("DATABASE_URL") or config.get_main_option("sqlalchemy.url")
    
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    # Captura a URL da variável de ambiente do Docker
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        # Se estiver no Docker, cria a conexão diretamente pela URL da Engine
        connectable = create_engine(
            database_url,
            poolclass=pool.NullPool,
        )
    else:
        # Se rodar localmente fora do Docker, cai no fallback do alembic.ini
        connectable = engine_from_config(
            config.get_section(config.config_ini_section, {}),
            prefix="sqlalchemy.",
            poolclass=pool.NullPool,
        )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()