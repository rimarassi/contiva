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
| [Design system](design-system.md) | Cores, tipografia, botões, formulários, cartões, tabelas e componentes. |
| [Agente de IA financeiro](agente-de-ia-financeiro.md) | Agente LangChain 1.0, tools de banco, modelo `AIAnalysis`, command e exibição no dashboard. |
| [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) | Sprints, estado atual, próximos passos e critérios de conclusão. |

## Estado atual

O projeto concluiu as sprints 1 a 7 e 9 a 11:

- Setup com `.env` (variáveis lidas por `python-dotenv` e proteções de HTTPS quando `DJANGO_DEBUG=False`), usuários com login por email, design system, site público, dashboard, perfis, contas, categorias e transações implementados.
- Dashboard consolidado com saldo total, entradas e saídas do mês, contas e últimas transações.
- Testes automatizados das regras principais.

A **Sprint 8 (agente de IA financeiro)** está em andamento: dependências (`langchain`, `langchain-groq`), variáveis da IA (`GROQ_API_KEY`, `AI_MODEL_NAME`) e documentação concluídas; modelo `AIAnalysis`, agente, command e cartão do dashboard ainda pendentes. O comportamento esperado está em [Agente de IA financeiro](agente-de-ia-financeiro.md). A **Sprint 12 (Docker)** é a etapa final pendente.

Consulte [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) para o detalhamento.
