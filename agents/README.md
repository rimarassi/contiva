# Agentes do Contiva

Índice dos agentes de IA do time de desenvolvimento. Cada arquivo `.md` contém um agente no formato do OpenCode V2: frontmatter com configuração e corpo com o system prompt.

## Time

| Agente | Arquivo | Modo | Responsabilidade | Quando usar |
|--------|---------|------|------------------|-------------|
| **Tech Lead** | [tech-lead.md](tech-lead.md) | `all` | Planeja a sprint, divide tarefas, revisa código e integra o trabalho. | No início de uma sprint ou tarefa, em decisões de arquitetura e na revisão final. |
| **Backend Django** | [backend-django.md](backend-django.md) | `subagent` | Models, migrations, views, forms, autenticação, admin, segurança e testes Django. | Tarefas de backend, banco, regras de negócio, autenticação e isolamento de dados. |
| **Frontend Django + Tailwind** | [frontend-django-tailwind.md](frontend-django-tailwind.md) | `subagent` | Templates DTL, TailwindCSS, design system, componentes, responsividade e acessibilidade. | Criação de telas, componentes, layout, estilos e ajustes visuais. |
| **QA/Tester** | [qa-tester.md](qa-tester.md) | `subagent` | Validação E2E e visual no navegador com Playwright MCP, sem alterar o projeto. | Após cada implementação, antes de concluir uma tarefa ou sprint. |
| **Especialista em IA** | [ai_integration_expert.md](ai_integration_expert.md) | `subagent` | Agentes LangChain 1.0, tools de banco, prompts, camada de serviço e execução via management command. | Ao criar ou alterar integrações de IA, especialmente na app `ai`, e ao planejar novas análises com LLM. |

O **Especialista em IA** tem dois papéis: é o **guia de referência** para qualquer agente de IA do sistema (padrões de LangChain, isolamento por usuário, configuração de chaves e tratamento de falhas) e o **agente de automação** que implementa essas integrações quando solicitado. Novas funcionalidades de IA devem começar por ele e seguir `docs/agente-de-ia-financeiro.md`.

## Como usar

1. Leia `AGENTS.md`, `PRD.md` e `docs/readme.md` antes de começar.
2. Use o **Tech Lead** como agente principal para planejar e orquestrar.
3. O Tech Lead delega backend e frontend; depois o **QA** valida no navegador.
4. Corrija os achados com o agente da área e solicite nova validação.

### Ativação no OpenCode

Estes arquivos seguem o formato de agentes do OpenCode V2. Para que o OpenCode os descubra automaticamente, copie-os para `.opencode/agents/` na raiz do projeto (ou para `~/.config/opencode/agents/` para uso global). A pasta `agents/` é a fonte versionada e o índice.

Os IDs dos agentes passam a ser `tech-lead`, `backend-django`, `frontend-django-tailwind`, `qa-tester` e `ai-integration-expert`.

## Regras comuns

- **Fonte de verdade:** `PRD.md` e a pasta `docs/`.
- **Escopo:** nada além do que está no PRD; o projeto evita over engineering.
- **Código:** inglês, PEP 8, aspas simples, Class Based Views e recursos nativos do Django.
- **Interface:** textos em português brasileiro e o design system de `docs/design-system.md`.
- **Context7:** agentes de implementação técnica devem consultar o MCP Context7 antes de escrever código que use APIs de Django ou Tailwind.
- **Playwright:** o QA deve validar a interface no navegador real usando o MCP Playwright.
- **Banco:** `db.sqlite3` tem o usuário customizado (`users.User`) com `AUTH_USER_MODEL` já configurado e todas as migrações aplicadas. Nunca delete o banco nem edite migração aplicada sem aprovação explícita.

## Fora do time

Não foram criados agentes de produto, Scrum Master ou DevOps. O foco é a produção de código. Docker é tarefa da sprint final e ainda não há infraestrutura no projeto.
