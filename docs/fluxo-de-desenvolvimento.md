# Fluxo de desenvolvimento

O desenvolvimento é dividido em sprints definidas no [PRD](../PRD.md). Cada tarefa e subtarefa é marcada no PRD com `[x]` quando concluída.

## Sprints

| Sprint | Objetivo | Estado |
|--------|----------|--------|
| 1 — Setup do projeto | Django rodando, apps criadas, configurações base e variáveis de ambiente. | Concluída |
| 2 — Usuários e autenticação | Cadastro, login e logout com email. | Concluída |
| 3 — Design system e layout base | Base visual única para todas as telas. | Concluída |
| 4 — Site público e dashboard | Página pública e dashboard acessível após login. | Concluída |
| 5 — Perfis | Perfil criado automaticamente e editável. | Concluída |
| 6 — Contas bancárias | CRUD completo de contas com saldo. | Concluída |
| 7 — Categorias | CRUD de categorias de entrada e saída. | Concluída |
| 8 — Agente de IA financeiro | Análises personalizadas com LangChain 1.0, Groq e histórico. | Em andamento (dependências, variáveis da IA e documentação concluídas) |
| 9 — Transações | CRUD de transações com filtros e paginação. | Concluída |
| 10 — Dashboard completo | Consolidação das informações financeiras. | Concluída |
| 11 — Testes | Testes automatizados das regras principais. | Concluída |
| 12 — Docker | Empacotamento do projeto em container. | Não iniciada |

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
- `.env` local (não versionado) e `.env.example` versionado, carregados por `python-dotenv` em `core/settings.py`.
- `SECRET_KEY`, `DEBUG` e `ALLOWED_HOSTS` lidos de `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS`, com falha explícita sem a chave secreta.
- Proteções de HTTPS (redirect, cookies seguros e HSTS) ativadas quando `DJANGO_DEBUG=False`.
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

1. Dependências e variáveis da IA configuradas e documentação da Sprint 8 concluída; seguir pelo modelo `AIAnalysis` e pela camada de serviço em `ai/`.
2. Implementar as tools, o agente LangChain e o command `run_finance_analysis`.
3. Exibir a última análise no dashboard e validar o fluxo com dados reais de um usuário.
4. Depois da Sprint 8, concluir a Sprint 12 (Docker), sem antecipar funcionalidades.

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
