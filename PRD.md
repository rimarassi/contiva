# PRD — Contiva

> Product Requirement Document do sistema de gestão de finanças pessoais **Contiva**.
> Versão 1.0 · Dezembro de 2026

---

## 1. Visão geral

### 1.1 Sobre o produto

O **Contiva** é um sistema web de gestão de finanças pessoais. Ele permite que cada usuário cadastre suas contas bancárias, organize suas transações em categorias e acompanhe entradas, saídas e saldo em um dashboard simples e visualmente moderno.

O produto é construído com **Django full stack** (templates renderizados no servidor, sem SPA), com interface em **português brasileiro**, tema escuro sóbrio e design responsivo feito com **TailwindCSS**.

### 1.2 Propósito

Oferecer uma ferramenta enxuta e fácil de usar para que pessoas físicas controlem a própria vida financeira, sabendo quanto têm, quanto entrou e quanto saiu, sem a complexidade de softwares financeiros tradicionais.

Princípio central do projeto: **simplicidade**. Nada além do que foi solicitado, sem over engineering.

### 1.3 Público alvo

- Pessoas físicas que querem sair das planilhas e controlar receitas e despesas.
- Usuários com pouca familiaridade com finanças, que precisam de uma interface clara.
- Usuários que acessam tanto pelo desktop quanto pelo celular.

### 1.4 Objetivos

| # | Objetivo | Descrição |
|---|----------|-----------|
| O1 | Cadastro e acesso simples | Usuário cria conta e entra com email e senha. |
| O2 | Controle de contas | Usuário gerencia suas contas bancárias e vê o saldo de cada uma. |
| O3 | Organização por categorias | Usuário classifica cada transação como entrada ou saída em uma categoria. |
| O4 | Registro de transações | Usuário registra, edita, filtra e exclui entradas e saídas. |
| O5 | Visão consolidada | Dashboard com saldo total, entradas e saídas do mês e últimas transações. |
| O6 | Identidade visual consistente | Todas as telas seguem o mesmo design system. |
| O7 | Código simples e mantível | Django nativo, Class Based Views, PEP 8 e aspas simples. |
| O8 | Análises com IA | Usuário recebe insights financeiros personalizados, gerados por um agente de IA a partir dos próprios dados. |

### 1.5 Fora de escopo (versão inicial)

- Docker (sprint final).
- Testes automatizados (sprint final).
- Qualquer funcionalidade não listada neste documento (metas, orçamentos, relatórios avançados, gráficos, importação de extratos, multi-moeda, API REST etc.).

---

## 2. Requisitos funcionais

### 2.1 Lista de requisitos

**Site público**
- RF01. Página inicial pública de apresentação do produto.
- RF02. A página pública tem botões **Cadastre-se** e **Entrar**.
- RF03. Usuário autenticado que acessa a página pública ou as telas de login/cadastro é redirecionado ao dashboard.

**Autenticação e usuários**
- RF04. Cadastro de usuário com email, senha e confirmação de senha.
- RF05. Login com **email** (não username) e senha.
- RF06. Logout.
- RF07. Após login, redirecionamento ao dashboard.
- RF08. Todas as telas internas exigem usuário autenticado.

**Perfil**
- RF09. Cada usuário possui um perfil criado automaticamente no cadastro (via signal).
- RF10. Usuário visualiza e edita os dados do próprio perfil.

**Contas bancárias**
- RF11. Criar, listar, editar e excluir contas bancárias.
- RF12. Cada conta mostra o saldo atual (saldo inicial + entradas − saídas).
- RF13. Usuário só enxerga e altera as próprias contas.

**Categorias**
- RF14. Criar, listar, editar e excluir categorias.
- RF15. Cada categoria é do tipo **entrada** ou **saída**.
- RF16. Usuário só enxerga e altera as próprias categorias.

**Transações**
- RF17. Criar, listar, editar e excluir transações (entradas e saídas).
- RF18. Cada transação possui conta, categoria, tipo, valor, data e descrição.
- RF19. A categoria escolhida deve ser do mesmo tipo da transação.
- RF20. Listagem de transações com filtros por tipo, conta, categoria e período, com paginação.
- RF21. Usuário só enxerga e altera as próprias transações.

**Dashboard**
- RF22. Exibir saldo total (soma dos saldos das contas).
- RF23. Exibir total de entradas e total de saídas do mês corrente.
- RF24. Exibir as últimas transações.
- RF25. Exibir saldo por conta.

**Agente de IA financeiro**
- RF26. Gerar uma análise financeira personalizada por usuário, a partir dos dados do próprio usuário (contas, categorias e transações).
- RF27. Persistir cada análise em `AIAnalysis`, mantendo histórico com data de criação, período analisado e estado da execução.
- RF28. Exibir no dashboard a última análise concluída do usuário, com estado vazio quando não houver nenhuma.
- RF29. Consultar o banco relacional apenas por meio de tools do agente, sempre filtradas pelo usuário da análise, nunca por parâmetro vindo do modelo.
- RF30. Permitir a execução da análise por linha de comando (`python manage.py run_finance_analysis`), para um usuário específico ou para todos os usuários com dados financeiros.

### 2.2 Fluxos de UX

```mermaid
flowchart TD
    A([Visitante acessa o site]) --> B[Página pública de apresentação]
    B --> C{Escolha}
    C -->|Cadastre-se| D[Formulário de cadastro]
    C -->|Entrar| E[Formulário de login por email]

    D --> D1{Dados válidos?}
    D1 -->|Não| D2[Exibe erros em português] --> D
    D1 -->|Sim| D3[Cria usuário e perfil via signal] --> F

    E --> E1{Credenciais válidas?}
    E1 -->|Não| E2[Exibe mensagem de erro] --> E
    E1 -->|Sim| F[Dashboard]

    F --> G[Menu principal]
    G --> H[Contas]
    G --> I[Categorias]
    G --> J[Transações]
    G --> K[Perfil]
    G --> L[Sair]

    H --> H1[Listar contas] --> H2[Criar / Editar / Excluir conta]
    H2 --> H1
    I --> I1[Listar categorias] --> I2[Criar / Editar / Excluir categoria]
    I2 --> I1
    J --> J1[Listar transações com filtros] --> J2[Criar / Editar / Excluir transação]
    J2 --> J1
    J2 --> F
    K --> K1[Ver perfil] --> K2[Editar perfil] --> K1

    L --> B
```

---

## 3. Requisitos não-funcionais

| # | Categoria | Requisito |
|---|-----------|-----------|
| RNF01 | Simplicidade | Projeto enxuto, sem over engineering e sem funcionalidades além das solicitadas. |
| RNF02 | Código | Código em inglês, aspas simples sempre que possível, padrão PEP 8. |
| RNF03 | Arquitetura de código | Class Based Views e recursos nativos do Django sempre que possível. |
| RNF04 | Organização | Cada domínio em uma app Django separada. |
| RNF05 | Signals | Quando usados, ficam em `signals.py` dentro da app correspondente. |
| RNF06 | Banco de dados | SQLite padrão do Django no ambiente local; PostgreSQL opcional no Docker. |
| RNF07 | Models | Toda tabela possui `created_at` e `updated_at`. |
| RNF08 | Idioma da interface | Todo texto exibido ao usuário em português brasileiro. |
| RNF09 | Responsividade | Layout funcional de 320 px (mobile) até telas grandes de desktop. |
| RNF10 | Design | Tema escuro, paleta neutra com um único acento e o mesmo design system em todas as telas. |
| RNF11 | Segurança | Autenticação nativa do Django, proteção CSRF, senhas com hash, isolamento de dados por usuário. |
| RNF12 | Acessibilidade básica | Contraste adequado, labels em todos os inputs, foco visível. |
| RNF13 | Localização | `LANGUAGE_CODE = 'pt-br'`, `TIME_ZONE = 'America/Sao_Paulo'`, valores monetários em R$. |
| RNF14 | Infraestrutura | Docker apenas nas sprints finais. |
| RNF15 | Qualidade | Testes automatizados apenas nas sprints finais. |

---

## 4. Arquitetura técnica

### 4.1 Stack

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.14+ |
| Framework | Django 6+ (full stack) |
| Frontend | Django Template Language + TailwindCSS |
| Banco de dados | SQLite (padrão local) ou PostgreSQL (Docker) |
| Autenticação | `django.contrib.auth` com model de usuário customizado (login por email) |
| Views | Class Based Views nativas (`TemplateView`, `ListView`, `CreateView`, `UpdateView`, `DeleteView`, `LoginView`, `LogoutView`) |
| Agente de IA | LangChain 1.x com `langchain-groq` e API da Groq (modelo `openai/gpt-oss-120b`) |
| Estilo de código | PEP 8, aspas simples |
| Tailwind | Carregado via CDN no template base para manter o setup simples |

### 4.2 Estrutura de diretórios

```
contiva
├── accounts        # contas bancárias
├── ai              # agente de IA financeiro e histórico de análises
├── categories      # categorias de lançamentos/transações
├── core            # configurações globais do projeto
├── db.sqlite
├── manage.py
├── profiles        # perfis de usuários
├── transactions    # transações: entradas e saídas
└── users           # usuários (herda do User padrão do Django)
```

Além da estrutura acima, serão criados apenas os diretórios necessários para as telas: `templates/` na raiz (com `base.html` e `components/`) e templates de cada app em `templates/<app>/`. A página pública e o dashboard ficam em `core`.

### 4.3 Responsabilidade de cada app

| App | Responsabilidade |
|-----|------------------|
| `core` | Settings, URLs raiz, página pública, dashboard, mixins e templates base. |
| `users` | Model de usuário com login por email, cadastro, login e logout. |
| `profiles` | Perfil do usuário, criação via signal, visualização e edição. |
| `accounts` | CRUD de contas bancárias e cálculo de saldo. |
| `categories` | CRUD de categorias de entrada e saída. |
| `transactions` | CRUD e filtros de transações. |
| `ai` | Agente de IA financeiro: tools de consulta, geração e histórico de análises. |

### 4.4 Estrutura de dados

```mermaid
erDiagram
    USER ||--|| PROFILE : possui
    USER ||--o{ ACCOUNT : possui
    USER ||--o{ CATEGORY : possui
    USER ||--o{ TRANSACTION : registra
    USER ||--o{ AI_ANALYSIS : gera
    ACCOUNT ||--o{ TRANSACTION : recebe
    CATEGORY ||--o{ TRANSACTION : classifica

    USER {
        int id PK
        string email UK
        string password
        string first_name
        string last_name
        boolean is_active
        boolean is_staff
        boolean is_superuser
        datetime date_joined
        datetime last_login
        datetime created_at
        datetime updated_at
    }

    PROFILE {
        int id PK
        int user_id FK "OneToOne"
        string full_name
        string phone
        datetime created_at
        datetime updated_at
    }

    ACCOUNT {
        int id PK
        int user_id FK
        string name
        string account_type "checking, savings, wallet, investment"
        string bank_name
        decimal initial_balance
        boolean is_active
        datetime created_at
        datetime updated_at
    }

    CATEGORY {
        int id PK
        int user_id FK
        string name
        string category_type "income, expense"
        datetime created_at
        datetime updated_at
    }

    TRANSACTION {
        int id PK
        int user_id FK
        int account_id FK
        int category_id FK
        string transaction_type "income, expense"
        decimal amount
        date date
        string description
        datetime created_at
        datetime updated_at
    }

    AI_ANALYSIS {
        int id PK
        int user_id FK
        string status "pending, completed, failed"
        date period_start
        date period_end
        text content
        string model_name
        text error_message
        datetime created_at
        datetime updated_at
    }
```

**Regras de dados**

- `User.email` é único e é o `USERNAME_FIELD`. O campo `username` é removido.
- `Profile` é criado automaticamente por signal em `profiles/signals.py` quando um `User` é criado.
- `Account.current_balance` é calculado (propriedade do model): `initial_balance` + soma das entradas − soma das saídas.
- `Category` tem nome único por usuário e tipo.
- `Transaction.amount` é sempre positivo; o sinal vem de `transaction_type`.
- `Transaction.category.category_type` deve ser igual a `Transaction.transaction_type` (validado em `clean()`).
- Exclusão de conta ou categoria com transações vinculadas é bloqueada (`on_delete=PROTECT`) com mensagem em português.
- Todo model tem `created_at` (`auto_now_add`) e `updated_at` (`auto_now`).
- `AIAnalysis` pertence a um `User` (`on_delete=CASCADE`, `related_name='ai_analyses'`), guarda um registro por execução do agente e nunca é editado manualmente. `content` fica vazio enquanto a análise está `pending` e `error_message` só é preenchido em `failed`.

---

## 5. Design system

Todas as telas usam o mesmo `base.html`, onde ficam os tokens e as classes de componente. Os templates apenas compõem essas classes; nenhum valor de cor, raio ou tipografia é escrito solto fora do `base.html`.

### 5.1 Direção visual

O Contiva é um aplicativo de extrato: denso, sóbrio e orientado a números. A interface usa fundo escuro em grafite quente, superfícies em degraus discretos, bordas finas e um único azul-cobalto como cor de ação. Não há gradientes, transparências, desfoques, sombras coloridas, emoji ou ícones decorativos. A hierarquia vem do tamanho do texto, do espaço em branco e da espessura da borda — não de efeitos.

Princípios:

- **O dado é o protagonista.** Valores monetários têm o maior peso visual da tela; títulos e rótulos são discretos.
- **Uma cor de ação.** O azul (`accent`) aparece apenas em ação primária, link ativo e foco. Verde e vermelho existem só para indicar entrada e saída de dinheiro.
- **Contido, não ornamentado.** Sem cartões flutuantes, sem cantos muito arredondados, sem "pílulas". Raio curto e fixo.
- **Denso e legível.** Espaçamento compacto o suficiente para ver o extrato inteiro, com respiro previsível entre blocos de 4 px.

### 5.2 Tokens de cor

Os tokens são declarados em `@theme` no `base.html` e consumidos como classes utilitárias (`bg-canvas`, `text-ink-2`, `border-line`).

| Token | Hex | Uso |
|-------|-----|-----|
| `canvas` | `#0C0E0D` | Fundo da página |
| `surface` | `#121513` | Fundo de cartões e tabelas |
| `raised` | `#171B18` | Campos, cabeçalho de tabela, hover de linha |
| `line` | `#232823` | Borda padrão e divisórias |
| `line-strong` | `#333A34` | Borda de botão secundário e checkbox |
| `ink` | `#E6E9E4` | Texto principal e valores monetários |
| `ink-2` | `#9BA49C` | Texto secundário, rótulos, células |
| `ink-3` | `#7C857D` | Texto auxiliar, cabeçalho de tabela, placeholder |
| `accent` | `#3B5BDB` | Ação primária e página atual |
| `accent-hover` | `#3350C0` | Hover da ação primária |
| `accent-soft` | `#8FA6F0` | Anel de foco, link ativo e borda de campo em foco |
| `income` | `#4CC38A` | Entradas |
| `expense` | `#F0736A` | Saídas, erro de campo e ação destrutiva textual |
| `danger` | `#B23A36` | Fundo de confirmação de exclusão |
| `danger-hover` | `#98302D` | Hover da confirmação de exclusão |
| `warning` | `#D9A441` | Status inativo e avisos |

**Regras de uso**

- `income` e `expense` só aparecem em valores, sinais (`+`/`−`) e badges de tipo. Nunca em títulos, bordas de cartão ou ícones.
- Saldo total, saldo de conta e resumo do mês são neutros (`ink`); apenas saldo negativo usa `expense`.
- `accent` é reservado à ação primária da tela (uma por tela) e à página atual da paginação.
- `danger` não é usado em links de linha: ações destrutivas dentro de tabelas usam `text-expense` como texto e `danger` apenas no botão de confirmação.

**Contraste verificado**

| Combinação | Razão |
|------------|-------|
| `ink` sobre `canvas` | 15,8:1 |
| `ink-2` sobre `surface` | 7,2:1 |
| `ink-3` sobre `surface` | 4,8:1 |
| Branco sobre `accent` | 5,7:1 |
| `income` sobre `surface` | 8,3:1 |
| `expense` sobre `surface` | 6,5:1 |

### 5.3 Tipografia

Fonte única: **IBM Plex Sans** (Google Fonts) nos pesos 400, 500 e 600, com fallback `system-ui, sans-serif`. Nenhum texto usa peso 700; a diferença entre níveis vem de tamanho, peso contido e cor.

| Uso | Classe / valor |
|-----|----------------|
| Título de página (h1) | `.page-title` — 22 px, 600, `text-ink` |
| Título de seção (h2) | `.section-title` — 15 px, 600, `text-ink` |
| Rótulo de seção | `.eyebrow` — 11 px, 600, maiúsculas, `tracking-[0.06em]`, `text-ink-3` |
| Corpo e células | 14 px (`text-sm`), 400, `text-ink-2` |
| Texto auxiliar | 13 px, `text-ink-3` |
| Cabeçalho de tabela | 11 px, 600, maiúsculas, `text-ink-3` |
| Valor monetário em destaque | 22–28 px, 600, `.num` |
| Valor em tabela | 13 px, 500, `.num`, alinhado à direita |

`.num` aplica `tabular-nums`, para que algarismos não se desloquem entre linhas.

### 5.4 Espaçamento, raios e profundidade

- Contêiner: `max-w-6xl`, com `px-4 sm:px-6 lg:px-8` e `pt-6 pb-12`.
- Escala de espaço em múltiplos de 4 px; entre blocos de topo, 20–24 px.
- Preenchimento de cartão: 16 px no mobile, 20 px a partir de `sm`.
- Raios: `rounded-control` (6 px) para botões, campos, badges e paginação; `rounded-card` (10 px) para cartões e tabelas. Não há outros raios.
- Sem sombras. A separação entre planos vem de `canvas` → `surface` → `raised` e de uma borda de 1 px em `line`.
- Proibido no interior do app: `backdrop-blur`, `bg-gradient-*`, `shadow-*`, `rounded-full` e `opacity` sobre superfícies.

### 5.5 Botões

```html
{% include 'components/button.html' with label='Nova conta' href=url variant='primary' %}
{% include 'components/button.html' with label='Cancelar' href=url variant='secondary' %}
```

| Classe | Aparência | Uso |
|--------|-----------|-----|
| `.btn` | Base: altura 36 px, raio 6 px, 13 px/500, `gap` 6 px | Sempre combinada com uma variante |
| `.btn-primary` | Fundo `accent`, texto branco | Ação principal da tela |
| `.btn-secondary` | Borda `line-strong`, texto `ink` | Ação alternativa (Cancelar) |
| `.btn-ghost` | Só texto `ink-2` | Ação terciária em barras e cabeçalhos |
| `.btn-danger` | Borda `expense`, texto `expense` | Exclusão em linha |
| `.btn-danger-solid` | Fundo `danger` | Confirmação de exclusão |
| `.btn-sm` / `.btn-lg` | 32 px / 40 px | Ajuste pontual de densidade |

Regras: no máximo um `.btn-primary` por tela; ações em formulário ficam alinhadas à direita no desktop e empilhadas em largura total no mobile; nenhum botão usa ícone.

### 5.6 Formulários

Formulários de criação e edição são um `.card.card-body` com `{% csrf_token %}`, campos renderizados por `components/form_field.html` e ações por `components/form_actions.html`. As telas de login e cadastro usam o mesmo `.card` em largura `max-w-sm`, com botão de largura total.

```html
<form method="post" class="card card-body space-y-4">
  {% csrf_token %}
  {% include 'components/form_errors.html' with errors=form.non_field_errors %}
  {% include 'components/form_field.html' with field=form.name %}
  {% include 'components/form_field.html' with field=form.account_type %}
  {% include 'components/form_actions.html' with submit_label='Salvar' cancel_url=url %}
</form>
```

Classes de widget, aplicadas por `StyledFormMixin`:

| Classe | Aplicação |
|--------|-----------|
| `.field-label` | Rótulo sempre visível, 13 px/500, `text-ink-2` |
| `.field-input` | Altura 36 px, fundo `raised`, borda `line`, foco em `accent-soft` |
| `.field-select` | Variante de `select` (respiro à direita) |
| `.field-textarea` | Altura automática, mínimo de 96 px |
| `.field-checkbox` | 16 px, `accent-color` no azul |
| `.field-file` | Botão de arquivo discreto em `raised` |
| `.field-invalid` | Aplicada ao contêiner: borda do campo em `expense` |

Erros aparecem abaixo do campo em 13 px `text-expense` dentro de `role="alert"`, e erros gerais do formulário usam `components/form_errors.html` (`.alert.alert-error`). Texto de ajuda fica em `text-ink-3` sob o campo. O rótulo nunca é substituído por placeholder.

### 5.7 Cartões e grids

```html
<section class="card">
  <div class="card-header">
    <h2 class="section-title">Últimas transações</h2>
    <a href="..." class="btn btn-ghost btn-sm">Ver todas</a>
  </div>
  <div class="card-body">...</div>
</section>
```

- `.card` = `rounded-card border border-line bg-surface`.
- `.card-header` = cabeçalho com borda inferior, título à esquerda e ação à direita.
- `.card-body` = preenchimento interno padrão.

Grades usadas:

- Resumo do dashboard: uma faixa única com três colunas separadas por borda (`grid` + `divide-x`), não três cartões soltos.
- Conteúdo principal: `grid gap-4 lg:grid-cols-3` com a lista de transações em `lg:col-span-2` e as contas na coluna restante.
- Listas de registros: tabela (ver 5.8), nunca grade de cartões.

### 5.8 Tabelas, listas e valores

```html
<div class="card overflow-hidden">
  <div class="overflow-x-auto">
    <table class="ledger">
      <thead><tr><th>Data</th><th>Descrição</th><th class="text-right">Valor</th></tr></thead>
      <tbody>
        <tr><td>05/12</td><td>Salário</td><td class="text-right">{% include 'components/amount.html' with value=t.amount kind='income' signed=True %}</td></tr>
      </tbody>
    </table>
  </div>
</div>
```

- `.ledger` centraliza o estilo: cabeçalho em `raised`, 11 px maiúsculo `ink-3`; células 13 px `ink-2`; divisórias `line`; hover `raised/60`.
- Colunas de valor são sempre alinhadas à direita com `.num`; sinal (`+`/`−`) acompanha o valor.
- Abaixo de `lg`, a tabela dá lugar a uma lista de cartões compactos com o mesmo conteúdo (`.lg:hidden` / `.hidden lg:block`), sem rolagem horizontal.
- Ações de linha usam `.action-link` (13 px, `text-ink-2`) e `.action-link-danger` para exclusão.
- Listas vazias usam `components/empty_state.html`; paginação usa `components/pagination.html` com `.page-link`, `.page-link-active` e `.page-link-disabled`.
- Filtros usam `.field-input` dentro de um `.card` com grade responsiva (`sm:grid-cols-2 lg:grid-cols-5`) e botões de aplicar/limpar à direita.

### 5.9 Navegação

- **Desktop (`md+`):** barra superior de 56 px, fundo `canvas` com borda inferior `line`, sem desfoque. Logo em `text-ink`, links em `.nav-link` (13 px/500, `text-ink-2`) e botão **Sair** em `.btn.btn-secondary.btn-sm`.
- Link ativo: `.nav-link-active` — texto `ink` e borda inferior de 2 px em `accent`. Não há pílula de fundo.
- **Mobile:** botão de menu com `aria-controls`/`aria-expanded` alterna o painel `#mobile-menu`; links em `.nav-link-mobile`, ativo com borda esquerda em `accent`.
- O nome do app é texto, sem gradiente.
- Na página pública, **Entrar** e **Cadastre-se** aparecem na navbar e no hero, em todas as larguras, inclusive 320 px. A chamada final repete apenas **Cadastre-se** e o rodapé não traz links de acesso.

### 5.10 Mensagens, badges e estados

| Elemento | Classes | Uso |
|----------|---------|-----|
| Sucesso | `.alert.alert-success` | Confirmação de criação, edição ou exclusão |
| Erro | `.alert.alert-error` | Falha de validação e erro de exclusão protegida |
| Aviso | `.alert.alert-warning` | Restrições e pendências |
| Informação | `.alert.alert-info` | Contexto neutro |
| Badge de entrada | `.badge.badge-income` | Tipo da transação e categorias de entrada |
| Badge de saída | `.badge.badge-expense` | Tipo da transação e categorias de saída |
| Badge neutro | `.badge.badge-neutral` | Tipo de conta |
| Badge de aviso | `.badge.badge-warning` | Conta inativa, análise pendente |

`.alert` tem fundo `surface`, borda `line` e uma barra de 3 px à esquerda na cor do estado; o texto permanece em `ink` para leitura confortável. Mensagens são renderizadas por `components/messages.html` no topo do conteúdo e exibidas uma única vez, sem animação.

### 5.11 Layout base e componentes

```html
<body class="flex min-h-screen flex-col bg-canvas font-sans text-sm text-ink-2 antialiased">
  {% include 'components/navbar.html' %}
  <main id="conteudo" class="mx-auto w-full max-w-6xl flex-1 px-4 pb-12 pt-6 sm:px-6 lg:px-8">
    {% include 'components/messages.html' %}
    {% block content %}{% endblock %}
  </main>
</body>
```

Regra global de foco em `@layer base`:

```css
:where(a, button, input, select, textarea, summary):focus-visible {
  outline: 2px solid var(--color-accent-soft);
  outline-offset: 2px;
}
```

Nenhum elemento remove o contorno (`focus:outline-none`) e as transições não incluem `outline-color`, para que o foco apareça imediatamente.

Componentes em `templates/components/`: `navbar.html`, `messages.html`, `page_header.html`, `form_field.html`, `form_errors.html`, `form_actions.html`, `button.html`, `badge.html`, `amount.html`, `empty_state.html`, `pagination.html`, `confirm_delete.html`.

---

## 6. User stories

### Épico 1 — Site público e acesso

**US01. Conhecer o produto**
Como visitante, quero ver uma página de apresentação do Contiva para entender o que o sistema oferece.
*Critérios de aceite*
- [x] A página inicial é pública e não exige login.
- [x] Apresenta o produto e seus benefícios em português.
- [x] Possui botões **Cadastre-se** e **Entrar** visíveis.
- [x] Usuário autenticado é redirecionado ao dashboard.

**US02. Criar conta**
Como visitante, quero me cadastrar com email e senha para usar o sistema.
*Critérios de aceite*
- [x] O formulário pede email, senha e confirmação de senha.
- [x] Email já cadastrado exibe erro em português.
- [x] Senhas diferentes ou fracas exibem erro em português.
- [x] Após o cadastro, o perfil do usuário é criado automaticamente.
- [x] Após o cadastro, o usuário é autenticado e levado ao dashboard.

**US03. Entrar no sistema**
Como usuário, quero entrar com meu email e senha para acessar minhas finanças.
*Critérios de aceite*
- [x] O login usa email, não username.
- [x] Credenciais inválidas exibem mensagem de erro em português.
- [x] Login válido leva ao dashboard.
- [x] Rotas internas redirecionam para o login se o usuário não estiver autenticado.

**US04. Sair do sistema**
Como usuário, quero sair do sistema para proteger meus dados.
*Critérios de aceite*
- [x] O botão **Sair** está sempre visível no menu.
- [x] Após sair, o usuário volta à página pública.

### Épico 2 — Perfil

**US05. Gerenciar meu perfil**
Como usuário, quero ver e editar meus dados de perfil.
*Critérios de aceite*
- [x] A tela mostra nome completo, telefone e email.
- [x] O usuário edita nome completo e telefone.
- [x] Mensagem de sucesso é exibida após salvar.

### Épico 3 — Contas bancárias

**US06. Cadastrar contas**
Como usuário, quero cadastrar minhas contas bancárias para separar meu dinheiro por origem.
*Critérios de aceite*
- [x] Campos: nome, tipo, banco, saldo inicial.
- [x] A conta pertence ao usuário logado.
- [x] Após salvar, volta para a lista com mensagem de sucesso.

**US07. Ver, editar e excluir contas**
Como usuário, quero listar, editar e excluir minhas contas.
*Critérios de aceite*
- [x] A lista mostra apenas contas do usuário, com saldo atual.
- [x] Editar atualiza os dados e preserva as transações.
- [x] Excluir pede confirmação.
- [x] Conta com transações não pode ser excluída e mostra mensagem explicativa.

### Épico 4 — Categorias

**US08. Gerenciar categorias**
Como usuário, quero criar categorias de entrada e saída para classificar minhas transações.
*Critérios de aceite*
- [x] Campos: nome e tipo (entrada ou saída).
- [x] A lista mostra apenas categorias do usuário, com badge de tipo.
- [x] Editar e excluir funcionam com confirmação.
- [x] Categoria com transações não pode ser excluída.
- [x] Não é possível criar duas categorias com mesmo nome e tipo.

### Épico 5 — Transações

**US09. Registrar transações**
Como usuário, quero registrar entradas e saídas para acompanhar meu dinheiro.
*Critérios de aceite*
- [x] Campos: tipo, conta, categoria, valor, data, descrição.
- [x] Valor deve ser maior que zero.
- [x] Só é possível escolher contas e categorias do próprio usuário.
- [x] A categoria deve ser do mesmo tipo da transação.

**US10. Consultar e filtrar transações**
Como usuário, quero listar e filtrar minhas transações para encontrar lançamentos.
*Critérios de aceite*
- [x] Lista ordenada da mais recente para a mais antiga, paginada.
- [x] Filtros por tipo, conta, categoria e período.
- [x] Entradas em verde e saídas em vermelho.
- [x] Estado vazio amigável quando não há resultados.

**US11. Editar e excluir transações**
Como usuário, quero corrigir ou remover transações lançadas por engano.
*Critérios de aceite*
- [x] Editar atualiza saldos e dashboard.
- [x] Excluir pede confirmação e atualiza saldos.

### Épico 6 — Dashboard

**US12. Ver minha situação financeira**
Como usuário, quero um dashboard com o resumo das minhas finanças.
*Critérios de aceite*
- [x] Mostra saldo total, entradas do mês e saídas do mês.
- [x] Mostra saldo de cada conta.
- [x] Mostra as últimas transações.
- [x] Mostra estado vazio com orientação quando o usuário ainda não tem dados.

### Épico 7 — Inteligência artificial financeira

**US13. Receber uma análise financeira personalizada**
Como usuário, quero receber uma análise dos meus próprios dados financeiros com dicas práticas, para melhorar minha organização.
*Critérios de aceite*
- [x] A análise usa apenas dados do próprio usuário (contas, categorias e transações).
- [x] O texto é gerado em português brasileiro, com valores em reais.
- [x] A análise fica salva em `AIAnalysis` com data, período analisado e estado.
- [x] O dashboard mostra a última análise concluída, ou um estado vazio explicativo.
- [x] Falhas na geração não quebram o dashboard e ficam registradas com `failed` e a mensagem de erro.
- [x] A análise é disparada apenas pelo Django Command, sem endpoint HTTP.

---

## 7. Métricas de sucesso

### 7.1 KPIs de produto

| KPI | Descrição | Meta inicial |
|-----|-----------|--------------|
| Taxa de conversão do site público | Visitantes que concluem o cadastro | ≥ 10% |
| Taxa de ativação | Novos usuários que cadastram ao menos 1 conta e 1 transação em até 7 dias | ≥ 60% |
| Retenção em 30 dias | Usuários que voltam e registram transações após 30 dias | ≥ 40% |
| Disponibilidade | Tempo em que o sistema responde sem erro | ≥ 99% |

### 7.2 KPIs de usuário

| KPI | Descrição | Meta inicial |
|-----|-----------|--------------|
| Transações por usuário ativo/mês | Média de lançamentos registrados | ≥ 15 |
| Tempo para registrar uma transação | Do clique em "Nova transação" até salvar | ≤ 30 segundos |
| Usuários com 2+ categorias usadas | Indica organização das finanças | ≥ 70% |
| Frequência de acesso | Acessos por usuário ativo por semana | ≥ 2 |

### 7.3 KPIs técnicos

| KPI | Descrição | Meta inicial |
|-----|-----------|--------------|
| Tempo de carregamento do dashboard | Resposta do servidor | ≤ 1 s |
| Erros 500 | Erros inesperados por semana | 0 |
| Consistência visual | Telas que seguem o design system | 100% |

---

## 8. Riscos e mitigações

| # | Risco | Probabilidade | Impacto | Mitigação |
|---|-------|---------------|---------|-----------|
| R1 | Over engineering e aumento de escopo | Média | Alto | Seguir estritamente este PRD e rejeitar itens não solicitados. |
| R2 | Migração do model de usuário depois do primeiro `migrate` | Média | Alto | Criar e configurar o custom user (`AUTH_USER_MODEL`) antes da primeira migração. |
| R3 | Vazamento de dados entre usuários | Baixa | Alto | Filtrar todos os querysets por `request.user` e usar um mixin único de propriedade. |
| R4 | Inconsistência visual entre telas | Média | Médio | Usar `base.html` e componentes compartilhados; aplicar estilos de form em um único mixin. |
| R5 | Erros de arredondamento em valores monetários | Baixa | Alto | Usar `DecimalField` (nunca `FloatField`) com 2 casas decimais. |
| R6 | Limitações do SQLite com muitos acessos simultâneos | Baixa | Médio | Aceito para o escopo inicial; revisar apenas se o produto crescer. |
| R7 | Tailwind via CDN não indicado para produção | Média | Baixo | Aceito no início; avaliar build do Tailwind nas sprints finais. |
| R8 | Ausência de testes no início | Média | Médio | Sprint dedicada a testes ao final; validação manual em cada sprint. |
| R9 | Exclusão acidental de dados | Média | Médio | Tela de confirmação antes de qualquer exclusão e bloqueio com `PROTECT`. |
| R10 | Senhas fracas | Média | Médio | Usar os validadores de senha nativos do Django. |
| R11 | Vazamento de dados para o provedor de IA | Baixa | Alto | Tools criadas por usuário (closure), nenhum parâmetro de usuário exposto ao modelo e envio apenas de agregados e descrições. |
| R12 | Custo e limite de uso da API da Groq | Média | Médio | Uma análise por execução do command, sem agendamento automático, modelo fixo e período limitado ao mês corrente. |
| R13 | Resposta incorreta ou inventada do modelo | Média | Médio | System prompt proíbe inventar dados e recomendações de investimento; a análise é apresentada como sugestão, não como fato. |
| R14 | Chave da Groq exposta no repositório | Baixa | Alto | Chave lida de variável de ambiente (`GROQ_API_KEY`), nunca versionada. |

---

## 9. Agente de IA financeiro

### 9.1 Objetivo e motivação

O Contiva já mostra **o que aconteceu** com o dinheiro do usuário (saldos, entradas, saídas e transações). Falta a camada de interpretação: **o que esses números significam e o que fazer a seguir**.

O Agente de IA Financeiro fecha essa lacuna. Um agente construído com **LangChain 1.0** consulta os dados do usuário por meio de tools do Django ORM e devolve uma análise em linguagem natural, com diagnóstico e dicas práticas de organização financeira. Cada análise é individual: o agente só enxerga os dados do usuário que está sendo analisado.

Motivação:

- Transformar dados já cadastrados em valor percebido, sem exigir esforço extra do usuário.
- Dar orientação inicial a quem tem pouca familiaridade com finanças.
- Manter o produto simples: um texto útil no dashboard, não um assistente conversacional.

### 9.2 Escopo desta funcionalidade

**Dentro do escopo**

- Modelo `AIAnalysis` com histórico de análises por usuário.
- Camada de serviço que orquestra a chamada ao agente e a persistência.
- Agente LangChain 1.0 com tools de leitura do banco, usando Groq (`openai/gpt-oss-120b`).
- Django Command `run_finance_analysis` para disparar a análise.
- Exibição da última análise concluída no dashboard.

**Fora do escopo desta etapa**

- Endpoint HTTP, API REST, formulário ou botão que dispare a análise pela interface.
- Chat com o agente, streaming de resposta ou múltiplos turnos.
- Agendamento automático (cron, Celery, signals ou `automation`).
- Testes automatizados da integração com a Groq.
- Análise de períodos customizados pela interface, comparativos entre meses e projeções.

### 9.3 Fluxo completo

```mermaid
sequenceDiagram
    participant Dev as Desenvolvedor
    participant Cmd as run_finance_analysis
    participant Svc as analysis_service
    participant Agent as finance_insight_agent
    participant Tools as Tools (ORM)
    participant DB as SQLite
    participant Groq as Groq API
    participant Dash as Dashboard

    Dev->>Cmd: python manage.py run_finance_analysis
    Cmd->>Svc: generate_analysis_for_user(user, period)
    Svc->>DB: cria AIAnalysis(status=pending)
    Svc->>Agent: run_finance_agent(user, period)
    Agent->>Groq: prompt + definição das tools
    Groq-->>Agent: pedido de tool call
    Agent->>Tools: get_account_balances / get_period_summary / ...
    Tools->>DB: queries filtradas por user
    DB-->>Tools: agregados e transações
    Tools-->>Agent: resultado em texto
    Agent->>Groq: resultado da tool
    Groq-->>Agent: análise final em pt-BR
    Agent-->>Svc: texto da análise
    Svc->>DB: atualiza AIAnalysis(status=completed, content=texto)
    Note over Svc,DB: em caso de erro, status=failed + error_message
    Dash->>DB: última análise completed do usuário
    DB-->>Dash: content, período e data
    Dash-->>Dev: cartão "Análise com IA"
```

Passo a passo:

1. **Entrada** — o command recebe um usuário (`--user`) ou percorre todos os usuários com transações. O período padrão é o mês corrente.
2. **Registro pendente** — o serviço cria um `AIAnalysis` com `status='pending'` antes de chamar o modelo, garantindo rastreabilidade mesmo se a chamada falhar.
3. **Análise** — o agente recebe um prompt com o período e as tools disponíveis. Ele decide quais consultas fazer; as tools executam queries já filtradas pelo usuário.
4. **Persistência** — o texto final é salvo em `content` e o status vira `completed`. Exceções viram `failed` com `error_message` e log no console.
5. **Exibição** — o `DashboardView` busca a análise `completed` mais recente do usuário e a renderiza em um cartão. Sem análise, aparece um estado vazio explicando como gerar.

### 9.4 Estrutura de dados

Novo model em `ai/models.py`:

| Campo | Tipo | Regra |
|-------|------|-------|
| `user` | `ForeignKey` para `settings.AUTH_USER_MODEL` | `on_delete=CASCADE`, `related_name='ai_analyses'`. |
| `status` | `CharField(max_length=20)` com `TextChoices` | `pending`, `completed`, `failed`; padrão `pending`. |
| `period_start` | `DateField` | Primeiro dia do período analisado. |
| `period_end` | `DateField` | Último dia do período analisado. |
| `content` | `TextField(blank=True)` | Texto da análise gerada; vazio enquanto pendente. |
| `model_name` | `CharField(max_length=100)` | Padrão `openai/gpt-oss-120b`. |
| `error_message` | `TextField(blank=True)` | Preenchido apenas em `failed`. |
| `created_at` | `DateTimeField(auto_now_add=True)` | Momento da execução. |
| `updated_at` | `DateTimeField(auto_now=True)` | Última atualização do registro. |

Regras:

- `Meta.ordering = ['-created_at']` e `Meta.get_latest_by = 'created_at'`.
- O histórico é somente leitura: cada execução cria um registro novo, nunca sobrescreve o anterior.
- A análise mais recente é obtida com `user.ai_analyses.filter(status='completed').latest()` (ou `.first()` com o ordering).
- `__str__` retorna algo como `Análise de <email> em <data>`.
- Nenhum campo guarda o prompt bruto nem a conversa completa: apenas o texto final, para manter a tabela enxuta.

### 9.5 Tecnologias e dependências

| Item | Valor |
|------|-------|
| Framework de agente | LangChain 1.x (`langchain==1.5.3`, `create_agent`) |
| Integração com o provedor | `langchain-groq==1.2.1` (`ChatGroq`) |
| Provedor | Groq API |
| Modelo | `openai/gpt-oss-120b` |
| Configuração | `GROQ_API_KEY` e `AI_MODEL_NAME` no `.env`, lidos por `core/settings.py` |
| Temperatura | `0`, para respostas estáveis e menos inventadas |

Adições ao `requirements.txt`: `langchain` e `langchain-groq`, já instalados no `venv` (`1.5.3` e `1.2.1`). Nenhuma outra dependência entra nesta etapa: sem `pydantic-ai`, sem banco vetorial. O `.env` e o `python-dotenv` já são infraestrutura do projeto desde a Sprint 1, então a Sprint 8 apenas acrescenta `GROQ_API_KEY` e `AI_MODEL_NAME`.

### 9.6 Módulos e responsabilidades

```text
ai/
├── agents/
│   ├── __init__.py
│   └── finance_insight_agent.py   # agente LangChain: modelo, tools e system prompt
├── management/
│   ├── __init__.py
│   └── commands/
│       ├── __init__.py
│       └── run_finance_analysis.py  # command que dispara as análises
├── migrations/
├── services/
│   ├── __init__.py
│   └── analysis_service.py        # orquestra agente + persistência
├── admin.py                       # AIAnalysis somente leitura
├── apps.py                        # AiConfig
├── models.py                      # AIAnalysis
└── tests.py
```

| Módulo | Responsabilidade | Não faz |
|--------|------------------|---------|
| `ai/models.py` | `AIAnalysis` e as choices de status. | Não chama IA nem conhece LangChain. |
| `ai/services/analysis_service.py` | Define o período, cria o registro pendente, chama o agente, salva sucesso ou falha. | Não monta prompt, não define tools. |
| `ai/agents/finance_insight_agent.py` | Cria o `ChatGroq`, as tools por usuário, o `create_agent` e o system prompt; devolve o texto final. | Não grava no banco. |
| `ai/management/commands/run_finance_analysis.py` | Lê argumentos, seleciona usuários, chama o serviço e imprime o resumo. | Não contém regra de negócio. |
| `core/views.py` (`DashboardView`) | Disponibiliza a última análise concluída no contexto. | Não gera análise. |
| `templates/core/dashboard.html` | Cartão com a análise e o estado vazio. | Não interpreta o texto. |

### 9.7 Tools do agente

As tools são funções Python decoradas com `@tool` do LangChain, criadas por execução em uma **factory que recebe o `user` por closure**. O modelo nunca recebe nem informa o usuário; ele só escolhe qual consulta fazer e com qual período.

| Tool | Entrada | Saída |
|------|---------|-------|
| `get_account_balances` | — | Nome, tipo e saldo atual de cada conta do usuário. |
| `get_period_summary` | `period_start`, `period_end` | Total de entradas, total de saídas e resultado do período. |
| `get_expenses_by_category` | `period_start`, `period_end` | Gastos agrupados por categoria, do maior para o menor. |
| `get_recent_transactions` | `limit` (padrão 10) | Últimas transações com data, descrição, categoria, conta, tipo e valor. |

Regras das tools:

- Todo queryset é filtrado por `user=user` antes de qualquer agregação.
- Retornam texto curto e estruturado (uma linha por item), para gastar menos tokens.
- São somente leitura: nenhuma tool cria, altera ou exclui dados.
- Valores monetários saem formatados em reais para o modelo não errar a conversão.

### 9.8 Execução via Django Command

O comando fica em `ai/management/commands/run_finance_analysis.py`:

```powershell
# Analisa todos os usuários ativos que possuem transações
python manage.py run_finance_analysis

# Analisa um usuário específico, identificado pelo email
python manage.py run_finance_analysis --user admin@contiva.com
```

Comportamento:

- `--user` é opcional e aceita o email do usuário; email inexistente gera `CommandError` em português.
- Sem `--user`, percorre usuários ativos com pelo menos uma transação e ignora os demais.
- Usuários sem `GROQ_API_KEY` configurada recebem erro claro, sem criar análise.
- O comando imprime um resumo em português: quantos usuários foram analisados, quantos falharam e o identificador de cada `AIAnalysis` criada.
- A execução é síncrona e manual. Não há agendamento nesta etapa.

### 9.9 Exibição no dashboard

- `DashboardView` adiciona ao contexto `latest_ai_analysis`, a última `AIAnalysis` com `status='completed'` do usuário.
- O template renderiza um cartão **Análise com IA** com o texto (`linebreaks`), o período analisado e a data de geração.
- Sem análise concluída, o cartão mostra um estado vazio explicando que a análise é gerada pela equipe e será exibida ali.
- O restante do dashboard continua funcionando mesmo com o registro em `failed` ou inexistente.

### 9.10 Segurança, custo e falhas

- **Isolamento:** tools criadas por usuário; nenhum dado de outro usuário entra no prompt.
- **Chave:** `GROQ_API_KEY` apenas em variável de ambiente, nunca no repositório.
- **Dados enviados:** agregados, nomes de contas/categorias e descrições de transações recentes; nenhum dado sensível além do que o usuário já cadastrou.
- **Custo:** uma chamada por usuário por execução, com período limitado ao mês corrente e `get_recent_transactions` limitado.
- **Falha:** exceções são capturadas no serviço, registradas em `failed` com `error_message` e logadas; o command continua para os próximos usuários.
- **Alucinação:** o system prompt proíbe inventar valores, exige uso das tools e veda recomendação de investimento específico. O texto é apresentado como sugestão.

### 9.11 Critérios de conclusão da funcionalidade

- [x] `AIAnalysis` migrado e visível no admin, somente leitura.
- [x] `python manage.py run_finance_analysis --user <email>` gera um registro `completed` com texto em português.
- [x] Dashboard exibe a última análise concluída e o estado vazio quando não houver.
- [x] Nenhuma tool aceita usuário como parâmetro.
- [x] Sem chave configurada, o command falha com mensagem clara e não grava análise.
- [x] Documentação em `docs/agente-de-ia-financeiro.md` publicada e indexada.

---

### Critério geral de conclusão do projeto

- [x] Todas as sprints concluídas e todas as subtarefas marcadas.
- [x] Todos os requisitos funcionais (RF01 a RF30) atendidos.
- [x] Todos os requisitos não-funcionais (RNF01 a RNF15) atendidos.
- [x] Nenhuma funcionalidade fora do escopo deste PRD foi implementada.
