# Sistema de Reservas Universitário

API REST de alta performance para gerenciamento, controle de concorrência e auditoria de alocações de recursos acadêmicos (Salas, Projetores e Laboratórios). Desenvolvida com **FastAPI**, **SQLAlchemy ORM** e **PostgreSQL**.

A aplicação adota uma arquitetura em camadas estruturada (**Routers -> Services -> Repositories**) para garantir a separação ideal de conceitos, testabilidade e manutenibilidade do ecossistema.

---

##  Decisões de Engenharia & Cenários de Borda Tratados

1. **Race Conditions Mitigadas (RN-001):** Para evitar que dois agendamentos idênticos ocorram no mesmo milissegundo, foi implementado um índice composto multifuncional na tabela de reservas (`idx_recurso_periodo_status`) combinado com travas lógicas de validação no Repository.
2. **Imutabilidade de Estados Terminais (RN-004):** Reservas cujos estados atingiram as fases `CANCELADA` ou `CONCLUIDA` são blindadas contra modificações subsequentes no Service, protegendo o histórico do banco de manipulações inválidas.
3. **Cálculos Derivados na Borda (RN-003 e RN-005):** Validações temporais (como limite máximo de 4 horas por reserva e bloqueio de retroatividade) são processadas nativamente na camada de serialização do Pydantic, poupando processamento e conexões de banco desnecessárias.
4. **Tratamento de Exceções Padronizado:** Respostas de erro seguem rigorosamente os códigos HTTP semânticos (400, 403, 409) acompanhadas de payloads tipados contendo `error` e `message` para facilitar o consumo pelo Front-end.

---

## 📐 Regras de Negócio Implementadas (Mapeamento de Erros)

* **RN-001 (Sobreposição de Horários):** Retorna `HTTP 409 Conflict` se o recurso já estiver ocupado.
* **RN-002 (Restrição de Cargo):** Retorna `HTTP 403 Forbidden` caso um `ALUNO` tente reservar um `LABORATORIO`.
* **RN-003 (Duração Máxima):** Retorna `HTTP 400 Bad Request` se a diferença entre fim e início passar de 4 horas.
* **RN-004 (Estado Terminal):** Retorna `HTTP 400 Bad Request` se houver tentativa de mutação em reservas já canceladas/concluídas.
* **RN-005 (Agendamento Retroativo):** Retorna `HTTP 400 Bad Request` caso a data de início seja inferior ao horário UTC atual.

---

##  Arquitetura do Projeto

```text
sistema_reservas/
├── app/
│   ├── __init__.py
│   ├── config.py           # Gerenciamento de variáveis de ambiente
│   ├── database.py         # Configuração do Engine e Sessão do SQLAlchemy
│   ├── models.py           # Modelos declarativos do Banco de Dados
│   ├── schemas.py          # Schemas Pydantic (Validação e DTOs)
│   ├── repositories/       # Abstração de queries e persistência de dados
│   │   ├── __init__.py
│   │   └── reserva_repository.py
│   ├── services/           # Concentração das Regras de Negócio (RNs)
│   │   ├── __init__.py
│   │   └── reserva_service.py
│   └── routers/            # Exposição dos Endpoints (Rotas HTTP)
│       ├── __init__.py
│       └── reserva_router.py
├── requirements.txt        # Dependências do projeto
└── main.py                 # Ponto de entrada do FastAPI

Como Executar o Projeto Localmente
Siga o passo a passo abaixo para configurar e rodar o servidor em sua máquina:

1. Clonar o repositório e acessar a pasta
Bash
cd sistema_reservas
2. Isolar o ambiente com Virtual Environment (venv)
Bash
# Criar o ambiente virtual
python -m venv venv

# Ativar o ambiente virtual
# No Windows:
.\venv\Scripts\activate

# No Linux/Mac:
source venv/bin/activate
3. Instalar as dependências do ecossistema
Bash
pip install -r requirements.txt
Nota: Caso esteja instalando manualmente, utilize: pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic-settings

4. Configurar o Banco de Dados PostgreSQL
A aplicação busca por padrão uma instância local do Postgres. Certifique-se de que o serviço está ativo e crie o banco correspondente via terminal ou interface administrativa (pgAdmin/DBeaver):

SQL
CREATE DATABASE reservas_db;
(Opcional) Caso suas credenciais sejam diferentes do padrão postgresql://postgres:postgres@localhost:5432/reservas_db, defina a variável de ambiente antes de rodar:

Bash
export DATABASE_URL="postgresql://usuario:senha@host:port/nome_banco"
5. Iniciar o Servidor de Desenvolvimento
Bash
uvicorn main:app --reload
 Documentação Interativa da API (Swagger)
Com o servidor rodando, abra o seu navegador e acesse a interface interativa para testar os payloads e simular os cenários das regras de negócio:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc