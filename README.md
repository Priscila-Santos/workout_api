# WorkoutAPI

Uma API assíncrona para gerenciar competições de crossfit, permitindo cadastrar atletas, categorias e centros de treinamento. Desenvolvida com FastAPI, SQLAlchemy, Alembic e fastapi-pagination, rodando PostgreSQL em container Docker.

---

## Tecnologias Utilizadas

- Python 3.13  
- FastAPI (async)  
- SQLAlchemy 2.0 (async)  
- Pydantic  
- Alembic  
- fastapi-pagination  
- PostgreSQL (via Docker)  
- Docker & Docker Compose  
- Uvicorn

---

## Estrutura do Projeto

```bash
workout_api/
├── alembic/
│   ├── env.py
│   └── versions/
├── app/
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   ├── base.py
│   │   └── session.py
│   ├── models/
│   │   ├── atleta.py
│   │   ├── categoria.py
│   │   └── centro_treinamento.py
│   ├── routers/
│   │   ├── atleta.py
│   │   ├── categoria.py
│   │   └── centro_treinamento.py
│   ├── schemas/
│   │   ├── atleta.py
│   │   ├── categoria.py
│   │   └── centro_treinamento.py
│   └── main.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── alembic.ini
```

---

## Pré-requisitos

- Docker Desktop em execução  
- Acesso ao terminal (PowerShell, WSL ou similar)  
- Python 3.13 instalado para testes locais (opcional)

---

## Configuração do Ambiente

1. Criar arquivo `.env` na raiz do projeto com a URL do banco:

   ```dotenv
   DATABASE_URL=postgresql+asyncpg://workout_user:workout_pass@db:5432/workout_db
   ```

2. (Opcional) Criar e ativar ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux / macOS
   .\.venv\Scripts\Activate    # Windows PowerShell
   ```

3. Instalar dependências:

   ```bash
   pip install -r requirements.txt
   ```

---

## Executando com Docker Compose

1. Subir o serviço de banco:

   ```bash
   docker compose up -d
   ```

2. Verificar containers:

   ```bash
   docker compose ps
   ```

---

## Migrações com Alembic

1. Gerar migração automática:

   ```bash
   alembic revision --autogenerate -m "create tables"
   ```

2. Aplicar migrações:

   ```bash
   alembic upgrade head
   ```

Caso o comando `alembic` não seja reconhecido, ative o virtualenv ou use:

```bash
python -m alembic upgrade head
```

---

## Iniciando a API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

A documentação interativa estará disponível em `http://localhost:8000/docs`.

---

## Endpoints Principais

| Método | Rota               | Descrição                                  | Query Params          | Body                              |
| ------ | ------------------ | ------------------------------------------ | --------------------- | --------------------------------- |
| POST   | /athletes          | Cadastrar novo atleta                      |                       | AtletaCreate                      |
| GET    | /athletes          | Listar atletas (com paginação)             | nome, cpf             |                                   |
| POST   | /categoria         | Cadastrar nova categoria                   |                       | CategoriaCreate                   |
| GET    | /categoria         | Listar categorias                          |                       |                                   |
| POST   | /centro_treinamento| Cadastrar novo centro de treinamento       |                       | CentroTreinamentoCreate           |
| GET    | /centro_treinamento| Listar centros de treinamento              |                       |                                   |

### Paginação

Todos os endpoints de listagem usam `limit` e `offset` via fastapi-pagination. Exemplo:

```
GET /athletes?limit=10&offset=20
```

### Filtros em `/athletes`

- `nome`: busca parcial por nome  
- `cpf`: busca exata pelo CPF

---

## Formato de Resposta em GET /athletes

Cada atleta retorna apenas:

- nome  
- centro_treinamento (com id, nome, endereço e proprietário)  
- categoria (com id e nome)  

---

## Tratamento de Erros

Ao tentar cadastrar um atleta com CPF já existente, a API captura `sqlalchemy.exc.IntegrityError` e retorna:

- status_code: 303  
- body:  
  ```json
  {
    "detail": "Já existe um atleta cadastrado com o cpf: 12345678901"
  }
  ```

---

## Testes Automatizados

Os testes unitários e de integração foram construídos para garantir a qualidade da WorkoutAPI.

### Pré-requisitos

- Python 3.11 ativo  
- Dependências de teste instaladas:
  - pytest  
  - pytest-asyncio  
  - httpx  
  - anyio  

Instale-as com:

```bash
pip install pytest pytest-asyncio httpx anyio
```

### Estrutura dos Testes

- **tests/conftest.py**  
  Configura um banco SQLite em memória e substitui a sessão do PostgreSQL para isolar os testes.

- **tests/test_entities.py**  
  Contém casos para:
  - criação de categoria e centro de treinamento  
  - criação e listagem de atletas com filtros por nome e cpf  
  - paginação básica via fastapi-pagination  
  - tratamento de duplicidade de CPF, retornando status 303  

### Como Executar

No diretório raiz do projeto, execute:

```bash
pytest --maxfail=1 --disable-warnings -q
```

- `--maxfail=1` interrompe nos primeiros erros  
- `-q` gera saída concisa  

Os testes validam o funcionamento de todos os endpoints principais, garantindo criação, listagem, filtros, paginação e captura de `IntegrityError` para CPF duplicado.


## Exemplo de Uso

1. Cadastrar categoria:

   ```bash
   curl -X POST http://localhost:8000/categoria \
     -H "Content-Type: application/json" \
     -d '{"uuid":"...","nome":"RX"}'
   ```

2. Cadastrar centro de treinamento:

   ```bash
   curl -X POST http://localhost:8000/centro_treinamento \
     -H "Content-Type: application/json" \
     -d '{"id":"...","nome":"CrossFit Bahia","endereco":"Rua A","proprietario":"João"}'
   ```

3. Cadastrar atleta:

   ```bash
   curl -X POST http://localhost:8000/athletes \
     -H "Content-Type: application/json" \
     -d '{
       "id":"...",
       "nome":"Ana Silva",
       "cpf":"12345678901",
       "idade":30,
       "peso":68.5,
       "altura":1.72,
       "sexo":"F",
       "centro_treinamento_id":1,
       "categoria_id":1
     }'
   ```

4. Listar atletas paginados:

   ```bash
   curl http://localhost:8000/athletes?nome=Ana&limit=5&offset=0
   ```

---

## Contribuição

Contribuições são bem-vindas. Abra issues para sugestões e pull requests para melhorias.

