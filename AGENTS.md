# AGENTS.md

Contiva is a Django full-stack personal finance app: server-rendered templates, pt-BR interface, SQLite. `PRD.md` is the product source of truth; `docs/readme.md` indexes the project standards.

Stack: Python 3.14.5, Django 6.1.4, virtualenv in `venv/`. Windows/PowerShell environment.

## Current state

- Sprint 1 (setup) complete; Sprint 2 (custom user/auth) not started. The apps `users`, `profiles`, `accounts`, `categories`, and `transactions` are still empty Django skeletons: no models, views, forms, app URLs, or screen templates.
- The only configured route is `/admin/`.
- `core/settings.py` is already localized: `LANGUAGE_CODE='pt-br'`, `TIME_ZONE='America/Sao_Paulo'`, `TEMPLATES['DIRS'] = [BASE_DIR / 'templates']`, apps registered by AppConfig path.
- The root `templates/` folder exists but is empty.
- No CI, lint, formatter, Docker, or written tests. `tests.py` files are placeholders.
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
```

If activation is blocked, use `.\venv\Scripts\python.exe manage.py <command>` directly.

`requirements.txt` is UTF-16 LE with BOM; some file readers misdetect it as binary. `Get-Content requirements.txt` works. It contains only Django and its transitive dependencies; do not add packages without need.

## Database / custom user gotcha

- `db.sqlite3` already has Django's default `auth_user` table, 18 applied migrations, and 1 existing user.
- `PRD.md` requires `AUTH_USER_MODEL = 'users.User'` **before the first migrate**. That point has passed.
- Do not set `AUTH_USER_MODEL` and run `migrate` blindly. Flag the conflict and get explicit approval before recreating the dev database (which deletes the existing user) or planning a migration path.
- After model changes: `makemigrations`, then `migrate`. Never delete `db.sqlite3` without approval.

## Architecture

- One app per domain: `core` (settings, root URLs, public page, dashboard, mixins), `users` (custom email auth), `profiles`, `accounts`, `categories`, `transactions`.
- App URLs belong in `<app>/urls.py` with `app_name`, included from `core/urls.py`.
- Signals belong in `<app>/signals.py` and are imported in `<app>/apps.py` `ready()`.
- Shared ownership logic belongs in `core/mixins.py` (`UserOwnedMixin`); form widget styling in `StyledFormMixin`.
- Templates: root `templates/`, per-app `templates/<app>/`, shared `templates/components/`. Only the empty root folder exists; `base.html` and components belong to Sprint 3.

## Conventions that differ from defaults

- PEP 8, single quotes, English identifiers, pt-BR user-facing text.
- Class-based views and native Django features over custom code.
- Models: `created_at`/`updated_at` on every table; money as `DecimalField` with 2 decimals, never `FloatField`; `PROTECT` for accounts/categories referenced by transactions.
- Custom user: unique email as `USERNAME_FIELD`, no username.
- Filter every user-owned queryset by `request.user`; internal views use `LoginRequiredMixin`.
- Each app registers in `INSTALLED_APPS` via its AppConfig path (`users.apps.UsersConfig`), not the bare app name.

## Scope guard

- No features outside `PRD.md`: no API, charts, budgets, goals, imports, or multi-currency.
- Docker and automated tests are final-sprint work, not now.
- Keep changes small; this project explicitly avoids over-engineering.

## Docs

- `PRD.md` — requirements, data rules, design system, sprint checklist.
- `docs/readme.md` — index of standards; update it if conventions change.
- `agents/README.md` — index of the project's AI development agents.
