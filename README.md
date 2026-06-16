# Sistema de Reservas Universitário

API REST desenvolvida com FastAPI, SQLAlchemy, Alembic e PostgreSQL para gerenciamento e auditoria de alocações de recursos.

## Decisões de Engenharia & Cenários de Borda Tratados
1. **Race Conditions:** Mitigado via criação de um índice composto multifuncional na Migration 2 para travar de forma consistente as buscas de sobreposição.
2. **Estados Terminais:** Reservas marcadas como CANCELADA ou CONCLUIDA bloqueiam mutações subsequentes protegendo a idoneidade do histórico.
3. **Cálculos Derivados:** Validações de limites de tempo implementadas nativamente no Pydantic prevenindo estouros no banco.

## Como Executar Localmente
Siga as instruções do terminal logo abaixo deste documento.