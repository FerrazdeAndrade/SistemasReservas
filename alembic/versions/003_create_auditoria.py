"""create auditoria

Revision ID: 003
Revises: 002
Create Date: 2026-06-13 10:30:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = '003'
down_revision = '002'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'auditorias',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('entidade', sa.String(), nullable=False),
        sa.Column('entidade_id', sa.UUID(), nullable=False),
        sa.Column('acao', sa.String(), nullable=False),
        sa.Column('detalhes', sa.JSON(), nullable=True),
        sa.Column('criado_em', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('auditorias')