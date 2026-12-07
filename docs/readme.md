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
| [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) | Sprints, estado atual, próximos passos e critérios de conclusão. |

## Estado atual

O projeto concluiu a **Sprint 1 (setup)**:

- Ambiente virtual, Django e dependências instalados.
- Projeto `core` criado e apps `users`, `profiles`, `accounts`, `categories` e `transactions` criadas.
- Apps registradas em `INSTALLED_APPS` pelo caminho da classe de configuração.
- `LANGUAGE_CODE`, `TIME_ZONE` e `TEMPLATES['DIRS']` configurados; pasta `templates/` criada.
- Ainda não há models, views, formulários, URLs de apps nem templates implementados.

Consulte [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) para o detalhamento.
