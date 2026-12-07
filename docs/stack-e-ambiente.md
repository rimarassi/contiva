# Stack e ambiente

## Tecnologias

| Camada | Tecnologia |
|--------|------------|
| Linguagem | Python 3.14.5 |
| Framework | Django 6.1.4 |
| Frontend | Django Template Language + TailwindCSS |
| Banco de dados | SQLite (`db.sqlite3`) |
| Autenticação | `django.contrib.auth` (modelo de usuário customizado previsto) |
| Views | Class Based Views nativas do Django |

O ambiente virtual fica em `venv/` na raiz do projeto.

## Dependências

O `requirements.txt` contém apenas o Django e suas dependências:

```text
asgiref==3.13.0
Django==6.1.4
sqlparse==0.6.1
tzdata==2026.6
```

## Instalação

No PowerShell, a partir da raiz do projeto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

O servidor sobe em `http://127.0.0.1:8000/`. Hoje apenas a rota do admin está configurada: `http://127.0.0.1:8000/admin/`.

## Comandos úteis

| Comando | Uso |
|---------|-----|
| `python manage.py runserver` | Inicia o servidor de desenvolvimento. |
| `python manage.py makemigrations` | Gera migrações após alterar models. |
| `python manage.py migrate` | Aplica migrações no banco. |
| `python manage.py createsuperuser` | Cria um superusuário do admin. |
| `python manage.py shell` | Abre o shell interativo do Django. |
| `python manage.py test` | Executa os testes automatizados. |

## Configurações atuais

Definidas em `core/settings.py`:

| Configuração | Valor atual |
|--------------|-------------|
| `DEBUG` | `True` |
| `ALLOWED_HOSTS` | `[]` |
| `DATABASES` | SQLite em `BASE_DIR / 'db.sqlite3'` |
| `INSTALLED_APPS` | Apps padrão do Django + `accounts.apps.AccountsConfig`, `categories.apps.CategoriesConfig`, `profiles.apps.ProfilesConfig`, `transactions.apps.TransactionsConfig`, `users.apps.UsersConfig` |
| `TEMPLATES['DIRS']` | `[BASE_DIR / 'templates']` |
| `TEMPLATES['APP_DIRS']` | `True` |
| `LANGUAGE_CODE` | `'pt-br'` |
| `TIME_ZONE` | `'America/Sao_Paulo'` |
| `USE_I18N` / `USE_TZ` | `True` / `True` |
| `STATIC_URL` | `'static/'` |
| E-mail | Backend de console (`MAILERS`) |

## Pendências de configuração

Ainda não aplicado; entra nas próximas sprints:

- `AUTH_USER_MODEL` para o usuário customizado com login por email (Sprint 2).
- `LOGIN_URL`, `LOGIN_REDIRECT_URL` e `LOGOUT_REDIRECT_URL` (Sprint 2).

> A pasta `templates/` já existe vazia na raiz; o `base.html` e os componentes entram na Sprint 3.

> `DEBUG = True` e a `SECRET_KEY` atual são apenas para desenvolvimento. Não use esses valores em produção.
