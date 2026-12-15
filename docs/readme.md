# Documentação do Contiva

Índice da documentação do projeto. O **Contiva** é um sistema web de gestão de finanças pessoais feito com Django full stack, interface em português brasileiro e tema escuro.

> O [PRD](../PRD.md) é a fonte oficial de requisitos e do roadmap. Esta pasta documenta os padrões e guidelines que o código deve seguir.

## Documentos

| Documento | Conteúdo |
|-----------|----------|
| [Visão geral](visao-geral.md) | O que é o produto, princípio de simplicidade, escopo e estado atual. |
| [Stack e ambiente](stack-e-ambiente.md) | Tecnologias, versões, instalação, comandos e configurações atuais. |
| [Estrutura e arquitetura](estrutura-e-arquitetura.md) | Organização de pastas, responsabilidade das apps e onde cada arquivo fica. |
| [Padrões de código](padroes-de-codigo.md) | PEP 8, aspas simples, Class Based Views, signals, segurança e isolamento de dados. |
| [Padrões de dados](padroes-de-dados.md) | Regras de modelagem, valores monetários, relacionamentos e exclusões. |
| [Design system](design-system.md) | Tokens de cor, tipografia, componentes, padrões de tela e checklist de revisão. |
| [Agente de IA financeiro](agente-de-ia-financeiro.md) | Agente LangChain 1.x, tools de banco, modelo `AIAnalysis`, command e exibição no dashboard. |
| [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) | Sprints, estado atual, próximos passos e critérios de conclusão. |

## Estado atual

O projeto concluiu as sprints 1 a 12:

- Setup com `.env` (variáveis lidas por `python-dotenv` e proteções de HTTPS quando `DJANGO_DEBUG=False`), usuários com login por email, design system, site público, dashboard, perfis, contas, categorias e transações implementados.
- Dashboard consolidado com saldo total, entradas e saídas do mês, contas e últimas transações.
- Agente de IA financeiro com LangChain e Groq: modelo `AIAnalysis`, tools, service, command `run_finance_analysis` e última análise concluída exibida no dashboard.
- Testes automatizados cobrindo usuários, acesso, perfis, contas, categorias, transações, dashboard e agente de IA.
- Execução em Docker com `Dockerfile` e `docker-compose.yml` (Django + PostgreSQL); o ambiente local continua em SQLite.

O projeto está concluído conforme o [PRD](../PRD.md).

Consulte [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) para o detalhamento.
