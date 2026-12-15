# Padrões de código

## Princípios gerais

- Simplicidade acima de tudo: nada além do que foi solicitado.
- Preferir recursos nativos do Django.
- Não adicionar dependências ou abstrações sem necessidade.
- Manter o código consistente com o restante do projeto.

## Estilo Python

- Seguir o **PEP 8**.
- Usar **aspas simples** sempre que possível.
- Indentação com 4 espaços.
- Nomes de variáveis, funções, classes, campos e arquivos em **inglês**.
- Textos exibidos ao usuário em **português brasileiro**.
- Evitar comentários óbvios; o código deve ser legível por si só.

## Convenções Django

- Usar **Class Based Views** nativas.
- Uma app Django por domínio.
- Models, views, forms, URLs, admin, signals e testes nos arquivos padrão de cada app.
- URLs de app com `app_name` e inclusão via `include()` em `core/urls.py`.
- Signals em `signals.py`, importados no `ready()` da app.
- Formulários com widgets estilizados por um mixin único (`StyledFormMixin`).
- Isolamento de dados por usuário em um mixin único (`UserOwnedMixin`), filtrando os querysets por `request.user`.
- Views internas protegidas com `LoginRequiredMixin`.

## Segurança

- Usar a autenticação nativa do Django.
- Manter a proteção CSRF nos formulários (`{% csrf_token %}`).
- Senhas sempre com hash, usando os validadores nativos do Django.
- Garantir que cada usuário só acesse e altere os próprios dados.
- Não expor dados de um usuário para outro em listagens, detalhes, edições ou exclusões.
- Nunca versionar segredos: chaves, tokens e senhas ficam no `.env`, ignorado pelo git, e são lidos por `core/settings.py` com `python-dotenv`.
- Manter o `.env.example` atualizado com os nomes das variáveis, sempre sem valores reais.

## Valores monetários

- Usar `DecimalField` com 2 casas decimais.
- Nunca usar `FloatField` para dinheiro.
- O valor da transação é sempre positivo; o sinal vem do tipo (entrada ou saída).

## Banco de dados

- Usar SQLite por padrão no ambiente local; PostgreSQL é habilitado com `ENVIRONMENT=prd` (execução em Docker).
- Toda alteração de model deve gerar migração (`makemigrations`) e ser aplicada (`migrate`).
- O model de usuário customizado deve ser definido em `AUTH_USER_MODEL` antes da primeira migração.

## Interface

- Todo texto visível ao usuário em português brasileiro.
- Todas as telas devem usar o mesmo `base.html` e os mesmos componentes.
- Layout funcional de 320 px (mobile) até telas grandes.
- Labels em todos os inputs, contraste adequado e foco visível.

## Testes e Docker

- Os testes automatizados cobrem usuários, acesso, perfis, contas, categorias, transações, dashboard e agente de IA, inclusive em `profiles/tests.py` e `ai/tests.py`.
- Rodar `python manage.py test` antes de concluir qualquer alteração.
- Docker está configurado em `Dockerfile` e `docker-compose.yml`: os serviços `web` e `db` usam PostgreSQL com `ENVIRONMENT=prd`, enquanto o ambiente local continua em SQLite.

## Checklist antes de concluir uma tarefa

- [ ] O código segue PEP 8 e usa aspas simples.
- [ ] Nomes de código em inglês e textos de interface em português.
- [ ] A view é baseada em classe e usa recursos nativos quando possível.
- [ ] Os dados são filtrados pelo usuário logado.
- [ ] Models alterados têm migração.
- [ ] O layout segue o [design system](design-system.md).
- [ ] Nenhuma funcionalidade fora do escopo do PRD foi adicionada.
