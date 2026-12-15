# Padrões de dados

> Ainda não há models implementados. As regras abaixo estão definidas no [PRD](../PRD.md) e devem ser seguidas quando os models forem criados.

## Regras gerais

- Todo model possui `created_at` (`auto_now_add=True`) e `updated_at` (`auto_now=True`).
- Todo model implementa `__str__`.
- Valores monetários usam `DecimalField` com 2 casas decimais, nunca `FloatField`.
- O banco local padrão é o SQLite do Django; PostgreSQL é usado quando `ENVIRONMENT=prd` (ex.: Docker).

## Usuário

- O model de usuário é customizado e herda de `AbstractUser`.
- O campo `username` é removido.
- `email` é único e é o `USERNAME_FIELD`.
- `REQUIRED_FIELDS` é vazio.
- O manager customizado cria usuários e superusuários com email.
- `AUTH_USER_MODEL` deve ser configurado antes da primeira migração.

## Propriedade dos dados

- Contas, categorias e transações pertencem a um usuário (`ForeignKey` para o usuário).
- Todo queryset deve ser filtrado por `request.user`.
- O usuário nunca deve conseguir acessar dados de outro usuário, nem por URL direta.

## Relacionamentos e exclusões

- `Profile` tem relação `OneToOne` com `User` e é criado automaticamente por signal.
- `Account` e `Category` são referenciados por `Transaction` com `on_delete=PROTECT`.
- Excluir uma conta ou categoria com transações vinculadas é bloqueado, com mensagem em português.
- A exclusão de qualquer registro exige confirmação na interface.

## Regras específicas

### Conta

- Campos: nome, tipo, banco, saldo inicial e indicador de ativo.
- O saldo atual é calculado: saldo inicial + entradas − saídas.
- Enquanto não houver transações, o saldo atual é o saldo inicial.
- Ordenação padrão por nome.

### Categoria

- Campos: nome e tipo (entrada ou saída).
- O nome é único por usuário e tipo.
- Ordenação padrão por nome.

### Transação

- Campos: usuário, conta, categoria, tipo, valor, data e descrição.
- O valor deve ser maior que zero.
- O tipo da categoria deve ser igual ao tipo da transação, validado em `clean()`.
- Ordenação padrão: data decrescente e, em seguida, criação decrescente.

## Migrações

Após qualquer alteração de model:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Signals

- Signals ficam em `<app>/signals.py`.
- São importados no método `ready()` do `<app>/apps.py`.
- O signal em `profiles/signals.py` cria o `Profile` quando um `User` é criado.
