# Fluxo de desenvolvimento

O desenvolvimento é dividido em sprints definidas no [PRD](../PRD.md). Cada tarefa e subtarefa é marcada no PRD com `[x]` quando concluída.

## Sprints

| Sprint | Objetivo | Estado |
|--------|----------|--------|
| 1 — Setup do projeto | Django rodando, apps criadas e configurações base. | Em andamento |
| 2 — Usuários e autenticação | Cadastro, login e logout com email. | Não iniciada |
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

Concluído:

- Pasta do projeto e ambiente virtual (`venv`).
- Django instalado e `requirements.txt` gerado.
- Projeto criado com `django-admin startproject core .`, mantendo `manage.py` na raiz.
- `.gitignore` criado.
- Apps `users`, `profiles`, `accounts`, `categories` e `transactions` criadas.
- Apps registradas em `INSTALLED_APPS`.
- `tests.py` de cada app mantido sem testes escritos.

Pendente:

- Ajustar `LANGUAGE_CODE` para `pt-br` e `TIME_ZONE` para `America/Sao_Paulo`.
- Configurar `TEMPLATES['DIRS']` e criar a pasta `templates/`.
- Registrar as apps pelo caminho da classe de configuração.
- Preparar os `include` das URLs das apps em `core/urls.py`.
- Revisar `core/settings.py` e `core/urls.py` quanto a aspas simples e PEP 8.

## Próximos passos

1. Concluir as pendências da Sprint 1.
2. Iniciar a Sprint 2 pelo model de usuário customizado, configurando `AUTH_USER_MODEL` antes de novas migrações.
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
