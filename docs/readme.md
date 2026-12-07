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

O projeto concluiu as **Sprints 1 (setup)** e **2 (usuários e autenticação por email)**:

- Ambiente virtual, Django e dependências instalados; projeto `core` e apps `users`, `profiles`, `accounts`, `categories` e `transactions` criadas.
- Usuário customizado em `users` com email único como `USERNAME_FIELD`, sem username, e manager próprio para `create_user`/`create_superuser`.
- Login, cadastro e logout implementados com Class Based Views; admin de usuários customizado.
- `AUTH_USER_MODEL`, `LOGIN_URL`, `LOGIN_REDIRECT_URL` e `LOGOUT_REDIRECT_URL` definidos.
- As telas de login/cadastro e a página pública/dashboard pertencem às Sprints 3 e 4; até lá as rotas internas redirecionam para `/dashboard/`, que ainda não existe.
- As demais apps ainda não têm models, views, formulários, URLs nem templates.

Consulte [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md) para o detalhamento.
