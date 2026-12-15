# Estrutura e arquitetura

## Estrutura atual

```text
contiva/
├── accounts/          # app de contas bancárias
│   └── migrations/
├── agents/            # agentes de IA do time de desenvolvimento
├── ai/                # agente de IA financeiro
│   ├── agents/        # agente LangChain e tools
│   ├── management/commands/
│   ├── migrations/
│   └── services/      # orquestração das análises
├── categories/        # app de categorias
│   └── migrations/
├── core/              # configurações e URLs raiz
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── docs/              # documentação e padrões do projeto
├── profiles/          # app de perfis
│   └── migrations/
├── templates/         # templates globais (vazio por enquanto)
├── transactions/      # app de transações
│   └── migrations/
├── users/             # app de usuários
│   └── migrations/
├── venv/              # ambiente virtual (não versionar)
├── .gitignore
├── AGENTS.md
├── db.sqlite3         # banco SQLite (não versionar)
├── manage.py
├── OPENCODE.md
├── PRD.md
├── requirements.txt
└── TASKS.md
```

Cada app contém, por enquanto, apenas os arquivos gerados pelo Django: `__init__.py`, `admin.py`, `apps.py`, `models.py`, `tests.py`, `views.py` e `migrations/__init__.py`.

Ainda **não existem**:

- Arquivos `urls.py`, `forms.py`, `signals.py` ou `mixins.py`.
- Models, views, formulários ou testes implementados.
- Arquivos dentro de `templates/` e a pasta `static/`.

## Responsabilidade das apps

| App | Responsabilidade definida no PRD | Estado atual |
|-----|----------------------------------|--------------|
| `core` | Settings, URLs raiz, página pública, dashboard, mixins e templates base. | Implementada: settings, URLs raiz, página pública, dashboard e mixins. |
| `users` | Modelo de usuário com login por email, cadastro, login e logout. | Implementada: modelo, manager, admin, forms, views e URLs. |
| `profiles` | Perfil do usuário, criação via signal, visualização e edição. | Implementada: modelo, signal, detail/update, form e URLs. |
| `accounts` | CRUD de contas bancárias e cálculo de saldo. | Implementada: modelo, form, CRUD e saldo calculado. |
| `categories` | CRUD de categorias de entrada e saída. | Implementada: modelo, form, CRUD e URLs. |
| `transactions` | CRUD e filtros de transações. | Implementada: modelo, form, CRUD com filtros e paginação. |
| `ai` | Agente de IA financeiro, tools de consulta e histórico de análises. | Implementada: `AIAnalysis`, tools, service, command e cartão no dashboard. |

## Onde cada arquivo fica

| Tipo | Local |
|------|-------|
| Modelos | `<app>/models.py` |
| Views | `<app>/views.py` |
| Formulários | `<app>/forms.py` |
| Rotas da app | `<app>/urls.py` |
| Admin | `<app>/admin.py` |
| Signals | `<app>/signals.py` |
| Serviços de aplicação | `<app>/services/` |
| Management commands | `<app>/management/commands/` |
| Agentes de IA (LangChain) | `<app>/agents/` |
| Agentes de desenvolvimento | `agents/` |
| Testes | `<app>/tests.py` |
| Migrações | `<app>/migrations/` |
| Mixins compartilhados | `core/mixins.py` |
| Templates de cada app | `templates/<app>/` |
| Componentes reutilizáveis | `templates/components/` |
| Template base | `templates/base.html` |

## Organização de URLs

- `core/urls.py` é a URLconf raiz (`ROOT_URLCONF = 'core.urls'`).
- Hoje existe apenas a rota `admin/`.
- Cada app deve ter seu próprio `urls.py` com `app_name` e ser incluída em `core/urls.py` com `include()`.

## Convenções de arquitetura

- Uma app Django por domínio.
- Views baseadas em classes nativas: `TemplateView`, `ListView`, `CreateView`, `UpdateView`, `DeleteView`, `LoginView` e `LogoutView`.
- Recursos nativos do Django devem ser preferidos a implementações próprias.
- Signals ficam em `signals.py` dentro da app correspondente e são importados no método `ready()` do `apps.py`.
- A lógica de propriedade dos dados fica em um mixin único em `core/mixins.py`.
- O estilo dos widgets de formulário fica em um mixin único (`StyledFormMixin`), para manter todos os formulários iguais.
