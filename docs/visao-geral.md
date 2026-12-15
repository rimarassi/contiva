# Visão geral

## O que é o Contiva

O Contiva é um sistema web de gestão de finanças pessoais. Cada usuário pode cadastrar suas contas bancárias, organizar suas transações em categorias e acompanhar entradas, saídas e saldo em um dashboard.

O produto é construído com **Django full stack**: templates renderizados no servidor, sem SPA. A interface é em **português brasileiro**, com tema escuro sóbrio e layout responsivo usando **TailwindCSS**.

## Princípio central

**Simplicidade.** O projeto deve ficar enxuto, sem over engineering e sem funcionalidades além das definidas no [PRD](../PRD.md).

## Público-alvo

- Pessoas físicas que querem controlar receitas e despesas.
- Usuários com pouca familiaridade com finanças, que precisam de uma interface clara.
- Usuários que acessam pelo desktop e pelo celular.

## Escopo do produto

O escopo definido no PRD cobre:

- Cadastro e acesso com email e senha.
- Perfil do usuário.
- CRUD de contas bancárias, com saldo por conta.
- CRUD de categorias de entrada e saída.
- CRUD de transações, com filtros e paginação.
- Dashboard com saldo total, entradas e saídas do mês, últimas transações e a última análise do agente de IA.
- Empacotamento em Docker com PostgreSQL, executado pela sprint final.

## Fora de escopo

Não fazem parte da versão inicial:

- Metas, orçamentos, relatórios avançados, gráficos, importação de extratos, multi-moeda e API REST.
- Funcionalidades de IA além da análise do mês: chat, streaming, endpoint HTTP e agendamento.
- Qualquer funcionalidade não listada no PRD.

## Estado atual

Sprints 1 a 12 concluídas: autenticação por email, design system, site público, dashboard, perfis, contas, categorias, transações, agente de IA financeiro e empacotamento em Docker estão implementados. O projeto está concluído conforme o [PRD](../PRD.md). Consulte [Fluxo de desenvolvimento](fluxo-de-desenvolvimento.md).
