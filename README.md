# Contiva

Sistema web de gestão de finanças pessoais em Django, com interface em português brasileiro.

## Execução com Docker

O ambiente usa PostgreSQL e é composto pelos serviços `web` (Django) e `db` (PostgreSQL). O `migrate` é executado automaticamente na inicialização do serviço `web`.

### Pré-requisitos

- Docker com Docker Compose
- Arquivo `.env` na raiz do projeto com as variáveis de ambiente

Se ainda não existir `.env`, crie-o a partir do modelo e preencha os valores:

```powershell
Copy-Item .env.example .env
```

Variáveis necessárias para o Compose:

```dotenv
DJANGO_SECRET_KEY=sua-chave-secreta
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
POSTGRES_DB=contiva
POSTGRES_USER=contiva
POSTGRES_PASSWORD=sua-senha
POSTGRES_PORT=5432
```

O Compose define automaticamente `ENVIRONMENT=prd` e `POSTGRES_HOST=db` para o serviço `web`. O volume `postgres_data` persiste os dados do PostgreSQL entre reinicializações.

### Subir o ambiente

```powershell
docker compose up --build
```

Acesse em `http://localhost:8000/`.

Para subir em segundo plano:

```powershell
docker compose up --build -d
```

### Comandos úteis

```powershell
# Ver logs
docker compose logs -f web

# Criar superusuário
docker compose exec web python manage.py createsuperuser

# Rodar os testes
docker compose exec web python manage.py test

# Executar o agente de IA
docker compose exec web python manage.py run_finance_analysis

# Parar os serviços
docker compose down

# Parar e remover também o volume do PostgreSQL (apaga os dados)
docker compose down -v
```

## Execução local (sem Docker)

No PowerShell, a partir da raiz do projeto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# edite .env e preencha DJANGO_SECRET_KEY (e GROQ_API_KEY para o agente de IA)
python manage.py migrate
python manage.py runserver
```

Localmente o projeto usa SQLite (`db.sqlite3`) por padrão (`ENVIRONMENT=dev`). Para mais detalhes de arquitetura e padrões, consulte [`docs/readme.md`](docs/readme.md) e [`PRD.md`](PRD.md).
