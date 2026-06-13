"""add index

Revision ID: 002
Revises: 001
Create Date: 2026-06-13 10:15:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Índice adicionado estrategicamente para acelerar a query de checagem de concorrência e conflitos de horários
    op.create_index('idx_reservas_recurso_periodo', 'reservas', ['recurso_id', 'inicio', 'fim'])


def downgrade() -> None:
    op.drop_index('idx_reservas_recurso_periodo', table_name='reservas')