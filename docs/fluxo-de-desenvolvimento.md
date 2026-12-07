# Fluxo de desenvolvimento

O desenvolvimento é dividido em sprints definidas no [PRD](../PRD.md). Cada tarefa e subtarefa é marcada no PRD com `[x]` quando concluída.

## Sprints

| Sprint | Objetivo | Estado |
|--------|----------|--------|
| 1 — Setup do projeto | Django rodando, apps criadas e configurações base. | Concluída |
| 2 — Usuários e autenticação | Cadastro, login e logout com email. | Concluída |
| 3 — Design system e layout base | Base visual única para todas as telas. | Não iniciada |
| 4 — Site público e dashboard | Página pública e dashboard acessível após login. | Não iniciada |
| 5 — Perfis | Perfil criado automaticamente e editável. | Não iniciada |
| 6 — Contas bancárias | CRUD completo de contas com saldo. | Não iniciada |
| 7 — Categorias | CRUD de categorias de entrada e saída. | Não iniciada |
| 8 — Transações | CRUD de transações com filtros e paginação. | Não iniciada |
| 9 — Dashboard completo | Consolidação das informações financeiras. | Não iniciada |
| 10 — Testes | Testes automatizados das regras principais. | Não iniciada |
| 11 — Docker | Empacotamento do projeto em container. | Não iniciada |

## Estado da Sprint 1

Sprint concluída:

- Pasta do projeto e ambiente virtual (`venv`).
- Django instalado e `requirements.txt` gerado.
- Projeto criado com `django-admin startproject core .`, mantendo `manage.py` na raiz.
- `.gitignore` criado.
- Apps `users`, `profiles`, `accounts`, `categories` e `transactions` criadas, com `tests.py` intacto.
- Apps registradas em `INSTALLED_APPS` pelo caminho da classe de configuração.
- `LANGUAGE_CODE = 'pt-br'` e `TIME_ZONE = 'America/Sao_Paulo'`.
- `TEMPLATES['DIRS'] = [BASE_DIR / 'templates']` e pasta `templates/` criada na raiz (vazia).
- `core/urls.py` com `admin/` e comentário indicando os futuros `include()`.
- `python manage.py check` sem problemas.

## Estado da Sprint 2

Sprint concluída:

- `User` customizado herdando de `AbstractUser`, sem `username`, com `email` único, `created_at`/`updated_at` e `UserManager` próprio.
- `AUTH_USER_MODEL = 'users.User'` definido antes do primeiro `migrate`; `users.0001_initial` criada e aplicada.
- Admin de usuários com busca e ordenação por email, sem campo username.
- `SignUpForm`, `EmailAuthenticationForm`, `SignUpView`, `CustomLoginView` e `LogoutView` nativo.
- `users/urls.py` com `cadastro/`, `login/` e `logout/`, incluído em `core/urls.py`.
- `LOGIN_URL`, `LOGIN_REDIRECT_URL` e `LOGOUT_REDIRECT_URL` configurados; dashboard e página pública chegam na Sprint 4.
- Telas de login/cadastro ficam para a Sprint 3; até lá o GET dessas rotas não renderiza.

## Próximos passos

1. Iniciar a Sprint 3 pelo `base.html` e pelos componentes compartilhados.
2. Criar `templates/users/login.html` e `signup.html` integrados a `SignUpView` e `CustomLoginView`.
3. Seguir a ordem das sprints do PRD, sem antecipar funcionalidades.

## Critérios gerais de conclusão

- Todas as sprints concluídas e subtarefas marcadas no PRD.
- Todos os requisitos funcionais (RF01 a RF25) atendidos.
- Todos os requisitos não-funcionais (RNF01 a RNF15) atendidos.
- Nenhuma funcionalidade fora do escopo do PRD implementada.

## Regras do fluxo

- Código em inglês, aspas simples, PEP 8 e Class Based Views.
- Textos de interface em português brasileiro.
- Uma app Django por domínio.
- Não implementar nada além do que está no PRD.
- Validar manualmente cada fluxo ao final de cada sprint.
