# AGENTS.md

Contiva is a Django full-stack personal finance app: server-rendered templates, pt-BR interface, SQLite locally and PostgreSQL in Docker. `PRD.md` is the product source of truth; `docs/readme.md` indexes the project standards.

Stack: Python 3.14.5, Django 6.1.4, virtualenv in `venv/`. Windows/PowerShell environment.

## Current state

- Sprints 1–12 complete; the project is finished per `PRD.md`/`TASKS.md` and is in maintenance.
- `users` has the custom `User` (email as `USERNAME_FIELD`), `UserManager`, custom admin, `SignUpForm`, `EmailAuthenticationForm`, `SignUpView`, `CustomLoginView`, native `LogoutView` and `users/urls.py`. `profiles` has `Profile` (OneToOne with `User`, `related_name='profile'`), created automatically by `post_save` signal, plus detail/update views, `ProfileForm` and `profiles/urls.py`.
- `accounts`, `categories` and `transactions` are implemented: models, forms, class-based CRUD views, app URLs and templates. Transactions support filters and pagination; `Account.current_balance` is derived from them.
- Routes: `/admin/`, `users/` (`cadastro/`, `login/`, `logout/`), public home `/`, `/dashboard/`, `perfil/` (`''` detail, `editar/` update), `contas/`, `categorias/` and `transacoes/` (each with `nova/`, `<pk>/editar/` and `<pk>/excluir/`).
- `ai` implements the financial agent: `AIAnalysis` (history with status `pending`/`completed`/`failed`), read-only admin, LangChain tools in `ai/agents/finance_insight_agent.py` (factory filtered by user), service in `ai/services/analysis_service.py` (current month by default, persists success/failure) and the `run_finance_analysis` command (`--user <email>` optional). The dashboard shows the latest `completed` analysis. Requires `GROQ_API_KEY`; without it the command fails without creating a record. Feature specified in `PRD.md` §9 and `docs/agente-de-ia-financeiro.md`.
- `core/settings.py` is localized (`pt-br`, `America/Sao_Paulo`, root `templates/` dir, apps via AppConfig) and defines `AUTH_USER_MODEL = 'users.User'`, `LOGIN_URL = 'users:login'`, `LOGIN_REDIRECT_URL = '/dashboard/'`, `LOGOUT_REDIRECT_URL = '/'`. `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` come from `.env`, and `GROQ_API_KEY`/`AI_MODEL_NAME` are already read from it.
- `templates/` holds `base.html`, `components/`, and the `users/`, `core/`, `profiles/`, `accounts/`, `categories/` and `transactions/` app templates.
- Automated tests cover users, dashboard/access, profiles, accounts, categories, transactions and the AI agent (126 tests).
- No CI, lint or formatter. Docker is configured in `Dockerfile` and `docker-compose.yml` (web + PostgreSQL 17, `ENVIRONMENT=prd`, volume `postgres_data`); `README.md` documents its commands.
- Do not assume a feature exists because `PRD.md` describes it.

## Commands

```powershell
.\venv\Scripts\Activate.ps1
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py test
python manage.py test users.tests.YourTest.test_case
python manage.py createsuperuser
python manage.py check
```

If activation is blocked, use `.\venv\Scripts\python.exe manage.py <command>` directly. The AI command is `run_finance_analysis` (Sprint 8): `python manage.py run_finance_analysis [--user <email>]`; it needs a valid `GROQ_API_KEY`.

Environment variables live in `.env` (git-ignored, loaded by `python-dotenv`). Copy `.env.example` to `.env` before any command; without `DJANGO_SECRET_KEY` Django refuses to start. Never commit `.env` or real keys. With `DJANGO_DEBUG=False`, settings enables SSL redirect, secure cookies and HSTS, so only use it behind HTTPS.

`requirements.txt` is UTF-8, regenerated during Sprint 12; it includes `psycopg` for PostgreSQL. It is a `pip freeze` snapshot: Django, LangChain 1.x (`langchain`, `langchain-groq`) and transitive dependencies. Do not add packages without need.

## Database / custom user

- `db.sqlite3` was rebuilt on 2026-12-07 during Sprint 2: it had no tables and zero applied migrations, so `AUTH_USER_MODEL = 'users.User'` was set before the first `migrate` with no conflict.
- All migrations are applied, including `users.0001_initial`. The dev database holds one superuser, `admin@contiva.com` (password set during Sprint 2 setup).
- Do not delete `db.sqlite3` without approval.
- After model changes: `makemigrations`, then `migrate`. Never edit an applied migration.

## Architecture

- One app per domain: `core` (settings, root URLs, public page, dashboard, mixins), `users` (custom email auth), `profiles`, `accounts`, `categories`, `transactions`, and `ai` (AI financial agent: `agents/`, `services/`, `management/commands/`).
- App URLs belong in `<app>/urls.py` with `app_name`, included from `core/urls.py`.
- Signals belong in `<app>/signals.py` and are imported in `<app>/apps.py` `ready()`.
- Shared ownership logic belongs in `core/mixins.py` (`UserOwnedMixin`); form widget styling in `StyledFormMixin`.
- AI code is layered: `<app>/agents/` (model, tools, prompt), `<app>/services/` (orchestration and persistence), `<app>/management/commands/` (entry point). Never call an LLM from a view, model, signal or template.
- Templates: root `templates/`, per-app `templates/<app>/`, shared `templates/components/`; every screen extends `base.html`.

## Conventions that differ from defaults

- PEP 8, single quotes, English identifiers, pt-BR user-facing text.
- Class-based views and native Django features over custom code.
- Models: `created_at`/`updated_at` on every table; money as `DecimalField` with 2 decimals, never `FloatField`; `PROTECT` for accounts/categories referenced by transactions.
- Custom user: unique email as `USERNAME_FIELD`, no username.
- Filter every user-owned queryset by `request.user`; internal views use `LoginRequiredMixin`.
- Each app registers in `INSTALLED_APPS` via its AppConfig path (`users.apps.UsersConfig`), not the bare app name.

## Scope guard

- No features outside `PRD.md`: no API, charts, budgets, goals, imports, or multi-currency.
- Docker is done; only bug fixes and explicitly requested changes remain.
- AI scope is limited to `PRD.md` §9: no chat, streaming, HTTP endpoint, scheduling or analysis history UI until requested.
- Keep changes small; this project explicitly avoids over-engineering.

## Docs

- `PRD.md` — requirements, data rules, design system, sprint checklist.
- `docs/readme.md` — index of standards; update it if conventions change.
- `docs/agente-de-ia-financeiro.md` — AI agent behavior, command, maintenance and expansion.
- `agents/README.md` — index of the project's AI development agents.
- `agents/ai_integration_expert.md` — reference for building new LangChain/Django integrations.
