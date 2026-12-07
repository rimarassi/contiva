# AGENTS.md

Contiva is a Django full-stack personal finance app: server-rendered templates, pt-BR interface, SQLite. `PRD.md` is the product source of truth; `docs/readme.md` indexes the project standards.

Stack: Python 3.14.5, Django 6.1.4, virtualenv in `venv/`. Windows/PowerShell environment.

## Current state

- Sprint 1 (setup) and Sprint 2 (custom user/auth) complete. `users` has the custom `User` (email as `USERNAME_FIELD`), `UserManager`, custom admin, `SignUpForm`, `EmailAuthenticationForm`, `SignUpView`, `CustomLoginView`, native `LogoutView` and `users/urls.py`.
- Routes: `/admin/` and `users/` (`cadastro/`, `login/`, `logout/`). Dashboard (`/dashboard/`) and public page (`/`) arrive in Sprint 4.
- Login/signup are backend-only so far: `templates/users/login.html` and `signup.html` are Sprint 3 work, so GET on those pages raises `TemplateDoesNotExist` until then. Successful POSTs already redirect correctly.
- `core/settings.py` is localized (`pt-br`, `America/Sao_Paulo`, root `templates/` dir, apps via AppConfig) and defines `AUTH_USER_MODEL = 'users.User'`, `LOGIN_URL = 'users:login'`, `LOGIN_REDIRECT_URL = '/dashboard/'`, `LOGOUT_REDIRECT_URL = '/'`.
- Apps `profiles`, `accounts`, `categories`, and `transactions` are still empty skeletons: no models, views, forms, app URLs, or templates.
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

## Database / custom user

- `db.sqlite3` was rebuilt on 2026-12-07 during Sprint 2: it had no tables and zero applied migrations, so `AUTH_USER_MODEL = 'users.User'` was set before the first `migrate` with no conflict.
- All migrations are applied, including `users.0001_initial`. The dev database holds one superuser, `admin@contiva.com` (password set during Sprint 2 setup).
- Do not delete `db.sqlite3` without approval.
- After model changes: `makemigrations`, then `migrate`. Never edit an applied migration.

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
