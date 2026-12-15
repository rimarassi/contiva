# Stack e ambiente

## Tecnologias

| Camada | Tecnologia |
|--------|------------|
| Linguagem | Python 3.14.5 |
| Framework | Django 6.1.4 |
| Frontend | Django Template Language + TailwindCSS |
| Banco de dados | SQLite (`db.sqlite3`) local; PostgreSQL 17 no Docker |
| Autenticação | `django.contrib.auth` com modelo de usuário customizado (`users.User`) |
| Views | Class Based Views nativas do Django |

O ambiente virtual fica em `venv/` na raiz do projeto.

## Dependências

O `requirements.txt` é um snapshot do `pip freeze`, com dependências diretas e transitivas. Os grupos principais são:

- `Django` e `python-dotenv`, que carrega o `.env`.
- `langchain` e `langchain-groq`, usados pelo agente de IA.
- `psycopg[binary]`, usado quando o banco é PostgreSQL.

O **agente de IA (Sprint 8)** usa `langchain` e `langchain-groq`, instalados e registrados no `requirements.txt`: `langchain==1.5.3` e `langchain-groq==1.2.1` (família LangChain 1.x), com `groq`, `langgraph` e `pydantic` entre as dependências transitivas. Veja [Agente de IA financeiro](agente-de-ia-financeiro.md).

O suporte a **PostgreSQL** usa `psycopg[binary]` (`psycopg==3.3.10` e `psycopg-binary==3.3.10` no `requirements.txt`), ativado apenas quando `ENVIRONMENT=prd`.

## Instalação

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

O servidor sobe em `http://127.0.0.1:8000/`. Rotas principais: `/` (página pública), `/dashboard/`, `/admin/`, `users/`, `perfil/`, `contas/`, `categorias/` e `transacoes/`.

Sem `.env` válido o Django não inicia: `SECRET_KEY` vazia é erro de configuração.

## Variáveis de ambiente

Configurações sensíveis e específicas do ambiente ficam em `.env`, na raiz do projeto. O arquivo é carregado por `python-dotenv` no topo de `core/settings.py`, é ignorado pelo git e **nunca** deve ser commitado. O `.env.example` é o modelo versionado. Essa infraestrutura faz parte do setup do projeto (Sprint 1); a Sprint 8 acrescentou as variáveis da IA e a Sprint 12, as do PostgreSQL.

| Variável | Obrigatória | Uso |
|----------|-------------|-----|
| `DJANGO_SECRET_KEY` | Sim | `SECRET_KEY` do Django. Gere com `python -c "import secrets; print(secrets.token_urlsafe(50))"`. |
| `DJANGO_DEBUG` | Não (padrão `False`) | `True` no ambiente local; aceita `1`, `true`, `yes`, `on`. |
| `DJANGO_ALLOWED_HOSTS` | Não (padrão vazio) | Lista separada por vírgulas, ex.: `127.0.0.1,localhost`. |
| `GROQ_API_KEY` | Para usar o agente de IA | Chave da Groq usada pelo agente; sem ela o `run_finance_analysis` falha. |
| `AI_MODEL_NAME` | Não | Modelo do agente; padrão `openai/gpt-oss-120b`. |
| `ENVIRONMENT` | Não (padrão `dev`) | `dev` usa SQLite local; `prd` usa PostgreSQL (ex.: Docker). |
| `POSTGRES_DB` | Com `ENVIRONMENT=prd` | Nome do banco PostgreSQL. |
| `POSTGRES_USER` | Com `ENVIRONMENT=prd` | Usuário do PostgreSQL. |
| `POSTGRES_PASSWORD` | Com `ENVIRONMENT=prd` | Senha do PostgreSQL. |
| `POSTGRES_HOST` | Com `ENVIRONMENT=prd` | Host do banco (no Docker Compose, use o nome do serviço, ex.: `db`). |
| `POSTGRES_PORT` | Não | Porta do PostgreSQL; padrão `5432`. |

Regras:

- Nunca commitar `.env`, chaves, tokens ou senhas.
- Ao criar uma variável nova, adicione-a também ao `.env.example`, sem valor real.
- `python-dotenv` não sobrescreve variáveis já definidas no ambiente; um `$env:VAR` do PowerShell tem prioridade sobre o `.env`.

### Segurança em produção

Com `DJANGO_DEBUG=False`, `core/settings.py` ativa automaticamente:

| Configuração | Valor |
|--------------|-------|
| `SECURE_SSL_REDIRECT` | `True` |
| `SESSION_COOKIE_SECURE` | `True` |
| `CSRF_COOKIE_SECURE` | `True` |
| `SECURE_HSTS_SECONDS` | `31536000` (1 ano) |
| `SECURE_HSTS_INCLUDE_SUBDOMAINS` | `True` |

Use `DJANGO_DEBUG=False` apenas em ambiente com HTTPS e certificado válido. O HSTS faz o navegador recusar HTTP pelo período configurado; durante o desenvolvimento local (HTTP), mantenha `DJANGO_DEBUG=True`.

## Comandos úteis

| Comando | Uso |
|---------|-----|
| `python manage.py runserver` | Inicia o servidor de desenvolvimento. |
| `python manage.py makemigrations` | Gera migrações após alterar models. |
| `python manage.py migrate` | Aplica migrações no banco. |
| `python manage.py createsuperuser` | Cria um superusuário do admin. |
| `python manage.py shell` | Abre o shell interativo do Django. |
| `python manage.py test` | Executa os testes automatizados. |
| `python manage.py run_finance_analysis` | Gera as análises do agente de IA (Sprint 8). Aceita `--user <email>`. |
| `docker compose up --build` | Sobe os serviços `web` e `db` (Django + PostgreSQL). |
| `docker compose down` | Para os serviços; use `-v` para remover também o volume do PostgreSQL. |

## Configurações atuais

Definidas em `core/settings.py`:

| Configuração | Valor atual |
|--------------|-------------|
| `SECRET_KEY` | `DJANGO_SECRET_KEY` do `.env` |
| `DEBUG` | `DJANGO_DEBUG` do `.env` (`True` no ambiente local) |
| `ALLOWED_HOSTS` | `DJANGO_ALLOWED_HOSTS` do `.env` |
| `DATABASES` | SQLite em `BASE_DIR / 'db.sqlite3'` por padrão; PostgreSQL quando `ENVIRONMENT=prd` |
| `INSTALLED_APPS` | Apps padrão do Django + `accounts.apps.AccountsConfig`, `ai.apps.AiConfig`, `categories.apps.CategoriesConfig`, `profiles.apps.ProfilesConfig`, `transactions.apps.TransactionsConfig`, `users.apps.UsersConfig` |
| `TEMPLATES['DIRS']` | `[BASE_DIR / 'templates']` |
| `TEMPLATES['APP_DIRS']` | `True` |
| `LANGUAGE_CODE` | `'pt-br'` |
| `TIME_ZONE` | `'America/Sao_Paulo'` |
| `USE_I18N` / `USE_TZ` | `True` / `True` |
| `STATIC_URL` | `'static/'` |
| E-mail | Backend de console (`MAILERS`) |
| `GROQ_API_KEY` | `GROQ_API_KEY` do `.env` |
| `AI_MODEL_NAME` | `AI_MODEL_NAME` do `.env` (padrão `openai/gpt-oss-120b`) |

## Observações de configuração

O `.env` local já está criado e o `.env.example` está versionado. Para rodar o agente de IA, preencha `GROQ_API_KEY`. No deploy, defina `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS` com valores de produção.

> O `.env` local usa `DJANGO_DEBUG=True` e uma chave de desenvolvimento. Em produção, defina valores próprios e nunca reutilize este arquivo. `DEBUG = True` expõe detalhes de erro, então deve ficar `False` fora do ambiente local.
