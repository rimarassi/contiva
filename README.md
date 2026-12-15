# Contiva

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?logo=langchain&logoColor=white)

Sistema web de gestão de finanças pessoais feito com Django, com interface em português brasileiro e tema escuro. O usuário cadastra contas, categorias e transações, acompanha o saldo no dashboard e recebe uma análise financeira gerada por um agente de IA a partir dos próprios dados.

## Funcionalidades

**Acesso e perfil**

- Página inicial pública com apresentação do produto.
- Cadastro e login por email e senha, sem username.
- Perfil com nome completo e telefone.

**Finanças**

- Contas bancárias com saldo inicial, saldo atual calculado a partir das transações e tipo (corrente, poupança, carteira ou investimento).
- Categorias de entrada e saída, sem duplicidade de nome dentro do mesmo tipo.
- Transações com tipo, conta, categoria, valor, data e descrição, com validação de valor positivo e de categoria compatível com o tipo.
- Listagem de transações com filtros por tipo, conta, categoria e período, além de paginação.
- Bloqueio de exclusão de contas e categorias que possuem transações vinculadas.
- Isolamento total dos dados por usuário em todas as telas e consultas.

**Dashboard**

- Saldo total, entradas e saídas do mês, saldo por conta e últimas transações.
- Estado vazio com orientação para quem ainda não cadastrou dados.

**Análise com IA**

- Agente LangChain + Groq que consulta apenas os dados do usuário por meio de tools somente leitura.
- Análises persistidas em `AIAnalysis`, com período, status e mensagem de erro quando a geração falha.
- A última análise concluída é exibida no dashboard; a geração é disparada apenas pelo Django Command `run_finance_analysis`, sem endpoint HTTP.

## Stack

| Camada | Tecnologia |
|--------|------------|
| Back-end | Python 3.14 · Django 6.1 com views baseadas em classe |
| Banco de dados | SQLite no ambiente local · PostgreSQL 17 no Docker |
| Interface | Templates Django · Tailwind CSS 4 (CDN) · IBM Plex Sans |
| IA | LangChain 1.x · langchain-groq · Groq |
| Infraestrutura | Docker · Docker Compose |

## Estrutura do projeto

```text
contiva/
├── core/            # settings, URLs raiz, home, dashboard e mixins
├── users/           # usuário customizado com login por email
├── profiles/        # perfil do usuário (nome completo e telefone)
├── accounts/        # contas bancárias
├── categories/      # categorias de entrada e saída
├── transactions/    # transações, filtros e paginação
├── ai/              # agente LangChain, service e command de análise
├── templates/       # base, componentes compartilhados e telas por app
├── docs/            # padrões, arquitetura, design system e agente de IA
├── Dockerfile
├── docker-compose.yml
├── PRD.md           # requisitos e roadmap
└── TASKS.md         # checklist das sprints
```

## Como executar

### Com Docker (recomendado)

O ambiente usa PostgreSQL e é composto pelos serviços `web` (Django) e `db` (PostgreSQL). O `migrate` é executado automaticamente na inicialização do serviço `web`.

Pré-requisitos:

- Docker com Docker Compose.
- Arquivo `.env` na raiz do projeto.

Crie o `.env` a partir do modelo e preencha os valores:

```powershell
Copy-Item .env.example .env
```

Variáveis necessárias para o Compose:

```dotenv
DJANGO_SECRET_KEY=sua-chave-secreta
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
POSTGRES_DB=contiva
POSTGRES_USER=seu-usuario-do-postgres
POSTGRES_PASSWORD=sua-senha
POSTGRES_PORT=5432
```

O Compose define automaticamente `ENVIRONMENT=prd` e `POSTGRES_HOST=db` para o serviço `web`. O volume `postgres_data` persiste os dados do PostgreSQL entre reinicializações.

Subir o ambiente:

```powershell
docker compose up --build
```

Acesse em <http://localhost:8000/>. Para subir em segundo plano, use `docker compose up --build -d`.

Comandos úteis:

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

### Localmente (sem Docker)

Requisitos: Python 3.14 e PowerShell.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# edite .env e preencha DJANGO_SECRET_KEY (e GROQ_API_KEY para o agente de IA)
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Localmente o projeto usa SQLite (`db.sqlite3`) por padrão (`ENVIRONMENT=dev`).

## Variáveis de ambiente

Todas ficam no `.env` (não versionado), carregado por `python-dotenv`. Use `.env.example` como base.

| Variável | Obrigatória | Descrição |
|----------|-------------|-----------|
| `DJANGO_SECRET_KEY` | Sim | Chave secreta do Django; sem ela o projeto não inicia. |
| `DJANGO_DEBUG` | Não | `True` em desenvolvimento, `False` em produção (ativa SSL, cookies seguros e HSTS). |
| `DJANGO_ALLOWED_HOSTS` | Não | Hosts permitidos, separados por vírgula. |
| `ENVIRONMENT` | Não | `dev` (padrão, SQLite) ou `prd` (PostgreSQL). |
| `POSTGRES_DB` | Com `ENVIRONMENT=prd` | Nome do banco PostgreSQL. |
| `POSTGRES_USER` | Com `ENVIRONMENT=prd` | Usuário do PostgreSQL. |
| `POSTGRES_PASSWORD` | Com `ENVIRONMENT=prd` | Senha do PostgreSQL. |
| `POSTGRES_HOST` | Com `ENVIRONMENT=prd` | Host do banco; no Compose, `db`. |
| `POSTGRES_PORT` | Não | Porta do PostgreSQL (padrão `5432`). |
| `GROQ_API_KEY` | Só para a IA | Chave da Groq; sem ela o command de análise falha sem gravar registro. |
| `AI_MODEL_NAME` | Não | Modelo usado pelo agente (padrão `openai/gpt-oss-120b`). |

## Agente de IA financeiro

O agente fica em `ai/agents/finance_insight_agent.py` e expõe quatro tools somente leitura: saldo das contas, resumo do período, gastos por categoria e transações recentes. Todas são criadas já filtradas pelo usuário, e o texto final é gerado em português com valores em reais.

Para gerar uma análise:

```powershell
# Para todos os usuários ativos com transações
python manage.py run_finance_analysis

# Para um usuário específico
python manage.py run_finance_analysis --user usuario@example.com
```

O command exige `GROQ_API_KEY` configurada e grava o resultado em `AIAnalysis` (`pending`, `completed` ou `failed`). O dashboard mostra a última análise concluída e um estado vazio quando ainda não existe nenhuma.

## Testes

O projeto tem 126 testes automatizados cobrindo autenticação, controle de acesso, contas, categorias, transações, dashboard, perfil e agente de IA:

```powershell
python manage.py test
```

Para rodar apenas um app ou um caso específico:

```powershell
python manage.py test ai
python manage.py test profiles.tests.ProfileUpdateViewTests
```

## Documentação

| Documento | Conteúdo |
|-----------|----------|
| [`PRD.md`](PRD.md) | Requisitos, regras de dados, design system e roadmap. |
| [`TASKS.md`](TASKS.md) | Checklist de todas as sprints. |
| [`docs/readme.md`](docs/readme.md) | Índice dos padrões do projeto. |
| [`docs/estrutura-e-arquitetura.md`](docs/estrutura-e-arquitetura.md) | Organização de pastas e responsabilidades das apps. |
| [`docs/padroes-de-codigo.md`](docs/padroes-de-codigo.md) | Convenções de código, segurança e isolamento de dados. |
| [`docs/padroes-de-dados.md`](docs/padroes-de-dados.md) | Regras de modelagem e valores monetários. |
| [`docs/design-system.md`](docs/design-system.md) | Tokens, componentes e padrões de tela. |
| [`docs/agente-de-ia-financeiro.md`](docs/agente-de-ia-financeiro.md) | Funcionamento, manutenção e expansão do agente de IA. |
| [`docs/stack-e-ambiente.md`](docs/stack-e-ambiente.md) | Tecnologias, versões e configuração do ambiente. |
