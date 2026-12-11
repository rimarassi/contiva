# PRD — Contiva

> Product Requirement Document do sistema de gestão de finanças pessoais **Contiva**.
> Versão 1.0 · Dezembro de 2026

---

## 1. Visão geral

### 1.1 Sobre o produto

O **Contiva** é um sistema web de gestão de finanças pessoais. Ele permite que cada usuário cadastre suas contas bancárias, organize suas transações em categorias e acompanhe entradas, saídas e saldo em um dashboard simples e visualmente moderno.

O produto é construído com **Django full stack** (templates renderizados no servidor, sem SPA), com interface em **português brasileiro**, tema escuro, gradientes e design responsivo feito com **TailwindCSS**.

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
| RNF06 | Banco de dados | Apenas SQLite padrão do Django. |
| RNF07 | Models | Toda tabela possui `created_at` e `updated_at`. |
| RNF08 | Idioma da interface | Todo texto exibido ao usuário em português brasileiro. |
| RNF09 | Responsividade | Layout funcional de 320 px (mobile) até telas grandes de desktop. |
| RNF10 | Design | Tema escuro, gradientes e paleta harmônica, com o mesmo design system em todas as telas. |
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
| Banco de dados | SQLite (padrão do Django) |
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

Todas as telas usam o mesmo `base.html` e os mesmos componentes. As classes abaixo são TailwindCSS aplicadas diretamente nos templates Django.

### 5.1 Identidade visual

Estética moderna, fundo escuro com gradientes suaves em violeta, índigo e ciano, cartões levemente translúcidos e cantos arredondados.

### 5.2 Paleta de cores

| Função | Cor | Classe Tailwind |
|--------|-----|-----------------|
| Fundo da página | Slate 950 | `bg-slate-950` |
| Fundo de cartões | Slate 900 | `bg-slate-900/70` |
| Fundo de inputs | Slate 800 | `bg-slate-800` |
| Borda | Slate 700 | `border-slate-700` |
| Primária (início do gradiente) | Violet 600 | `from-violet-600` |
| Primária (fim do gradiente) | Indigo 500 | `to-indigo-500` |
| Destaque | Cyan 400 | `text-cyan-400` |
| Texto principal | Slate 100 | `text-slate-100` |
| Texto secundário | Slate 400 | `text-slate-400` |
| Entrada / sucesso | Emerald 400 | `text-emerald-400` |
| Saída / erro | Rose 400 | `text-rose-400` |
| Alerta | Amber 400 | `text-amber-400` |

**Gradientes padrão**

- Fundo geral: `bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950`
- Botão primário e destaques: `bg-gradient-to-r from-violet-600 to-indigo-500`
- Título de destaque: `bg-gradient-to-r from-violet-400 to-cyan-400 bg-clip-text text-transparent`

### 5.3 Tipografia

Fonte única: **Inter** (Google Fonts), com fallback `system-ui, sans-serif`.

| Uso | Classes |
|-----|---------|
| Título de página (h1) | `text-3xl font-bold text-slate-100` |
| Título de seção (h2) | `text-xl font-semibold text-slate-100` |
| Título de cartão (h3) | `text-lg font-medium text-slate-100` |
| Texto padrão | `text-base text-slate-300` |
| Texto auxiliar | `text-sm text-slate-400` |
| Valor monetário em destaque | `text-2xl font-bold` |

### 5.4 Botões

```html
<!-- Primário -->
<button class="inline-flex items-center justify-center rounded-lg bg-gradient-to-r from-violet-600 to-indigo-500 px-4 py-2 text-sm font-semibold text-white shadow-lg shadow-violet-900/30 transition hover:from-violet-500 hover:to-indigo-400 focus:outline-none focus:ring-2 focus:ring-violet-400">
  Salvar
</button>

<!-- Secundário -->
<a class="inline-flex items-center justify-center rounded-lg border border-slate-600 bg-slate-800 px-4 py-2 text-sm font-semibold text-slate-200 transition hover:bg-slate-700 focus:outline-none focus:ring-2 focus:ring-slate-500">
  Cancelar
</a>

<!-- Perigo -->
<button class="inline-flex items-center justify-center rounded-lg bg-rose-600 px-4 py-2 text-sm font-semibold text-white transition hover:bg-rose-500 focus:outline-none focus:ring-2 focus:ring-rose-400">
  Excluir
</button>
```

### 5.5 Inputs e formulários

```html
<form method="post" class="space-y-5 rounded-2xl border border-slate-700 bg-slate-900/70 p-6 backdrop-blur">
  {% csrf_token %}
  <div>
    <label for="{{ field.id_for_label }}" class="mb-1 block text-sm font-medium text-slate-300">
      {{ field.label }}
    </label>
    <input class="w-full rounded-lg border border-slate-700 bg-slate-800 px-3 py-2 text-slate-100 placeholder-slate-500 focus:border-violet-500 focus:outline-none focus:ring-2 focus:ring-violet-500/40">
    <p class="mt-1 text-sm text-rose-400">Mensagem de erro</p>
  </div>
  <div class="flex justify-end gap-3">
    <!-- botão secundário + botão primário -->
  </div>
</form>
```

Os widgets dos forms Django recebem essas classes via atributo `attrs` nos forms (ou em um mixin único de estilo), para que todos os formulários fiquem idênticos.

### 5.6 Cartões e grids

```html
<!-- Cartão -->
<div class="rounded-2xl border border-slate-700 bg-slate-900/70 p-6 backdrop-blur">...</div>

<!-- Grid de cartões de resumo (dashboard) -->
<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">...</div>

<!-- Grid de conteúdo principal -->
<div class="grid grid-cols-1 gap-6 lg:grid-cols-3">
  <div class="lg:col-span-2">...</div>
  <div>...</div>
</div>
```

### 5.7 Tabelas

```html
<div class="overflow-x-auto rounded-2xl border border-slate-700">
  <table class="min-w-full divide-y divide-slate-700 text-sm">
    <thead class="bg-slate-800/80 text-left text-slate-400">
      <tr><th class="px-4 py-3 font-medium">Coluna</th></tr>
    </thead>
    <tbody class="divide-y divide-slate-800 bg-slate-900/50 text-slate-200">
      <tr class="hover:bg-slate-800/50"><td class="px-4 py-3">Valor</td></tr>
    </tbody>
  </table>
</div>
```

### 5.8 Menu e navegação

- **Desktop:** barra superior fixa com logo à esquerda, links (Dashboard, Contas, Categorias, Transações, Perfil) e botão Sair à direita.
- **Mobile:** barra superior com botão de menu que abre um painel vertical (alternância simples com a classe `hidden` e um pequeno trecho de JavaScript).
- Link ativo: `text-white border-b-2 border-violet-500`. Link inativo: `text-slate-400 hover:text-slate-200`.

```html
<nav class="sticky top-0 z-50 border-b border-slate-800 bg-slate-950/80 backdrop-blur">
  <div class="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
    <a href="/" class="bg-gradient-to-r from-violet-400 to-cyan-400 bg-clip-text text-xl font-bold text-transparent">Contiva</a>
    <!-- links desktop: hidden md:flex -->
    <!-- botão mobile: md:hidden -->
  </div>
</nav>
```

### 5.9 Mensagens e badges

| Tipo | Classes |
|------|---------|
| Sucesso | `rounded-lg border border-emerald-500/30 bg-emerald-500/10 px-4 py-3 text-emerald-300` |
| Erro | `rounded-lg border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-rose-300` |
| Alerta | `rounded-lg border border-amber-500/30 bg-amber-500/10 px-4 py-3 text-amber-300` |
| Badge entrada | `rounded-full bg-emerald-500/10 px-2.5 py-0.5 text-xs font-medium text-emerald-400` |
| Badge saída | `rounded-full bg-rose-500/10 px-2.5 py-0.5 text-xs font-medium text-rose-400` |

### 5.10 Layout base

```html
<body class="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 font-sans text-slate-300 antialiased">
  {% include 'components/navbar.html' %}
  <main class="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
    {% include 'components/messages.html' %}
    {% block content %}{% endblock %}
  </main>
</body>
```

### 5.11 Componentes reutilizáveis (`templates/components/`)

`navbar.html`, `messages.html`, `form_field.html`, `page_header.html`, `empty_state.html`, `pagination.html`, `confirm_delete.html`.

---

## 6. User stories

### Épico 1 — Site público e acesso

**US01. Conhecer o produto**
Como visitante, quero ver uma página de apresentação do Contiva para entender o que o sistema oferece.
*Critérios de aceite*
- [ ] A página inicial é pública e não exige login.
- [ ] Apresenta o produto e seus benefícios em português.
- [ ] Possui botões **Cadastre-se** e **Entrar** visíveis.
- [ ] Usuário autenticado é redirecionado ao dashboard.

**US02. Criar conta**
Como visitante, quero me cadastrar com email e senha para usar o sistema.
*Critérios de aceite*
- [ ] O formulário pede email, senha e confirmação de senha.
- [ ] Email já cadastrado exibe erro em português.
- [ ] Senhas diferentes ou fracas exibem erro em português.
- [ ] Após o cadastro, o perfil do usuário é criado automaticamente.
- [ ] Após o cadastro, o usuário é autenticado e levado ao dashboard.

**US03. Entrar no sistema**
Como usuário, quero entrar com meu email e senha para acessar minhas finanças.
*Critérios de aceite*
- [ ] O login usa email, não username.
- [ ] Credenciais inválidas exibem mensagem de erro em português.
- [ ] Login válido leva ao dashboard.
- [ ] Rotas internas redirecionam para o login se o usuário não estiver autenticado.

**US04. Sair do sistema**
Como usuário, quero sair do sistema para proteger meus dados.
*Critérios de aceite*
- [ ] O botão **Sair** está sempre visível no menu.
- [ ] Após sair, o usuário volta à página pública.

### Épico 2 — Perfil

**US05. Gerenciar meu perfil**
Como usuário, quero ver e editar meus dados de perfil.
*Critérios de aceite*
- [ ] A tela mostra nome completo, telefone e email.
- [ ] O usuário edita nome completo e telefone.
- [ ] Mensagem de sucesso é exibida após salvar.

### Épico 3 — Contas bancárias

**US06. Cadastrar contas**
Como usuário, quero cadastrar minhas contas bancárias para separar meu dinheiro por origem.
*Critérios de aceite*
- [ ] Campos: nome, tipo, banco, saldo inicial.
- [ ] A conta pertence ao usuário logado.
- [ ] Após salvar, volta para a lista com mensagem de sucesso.

**US07. Ver, editar e excluir contas**
Como usuário, quero listar, editar e excluir minhas contas.
*Critérios de aceite*
- [ ] A lista mostra apenas contas do usuário, com saldo atual.
- [ ] Editar atualiza os dados e preserva as transações.
- [ ] Excluir pede confirmação.
- [ ] Conta com transações não pode ser excluída e mostra mensagem explicativa.

### Épico 4 — Categorias

**US08. Gerenciar categorias**
Como usuário, quero criar categorias de entrada e saída para classificar minhas transações.
*Critérios de aceite*
- [ ] Campos: nome e tipo (entrada ou saída).
- [ ] A lista mostra apenas categorias do usuário, com badge de tipo.
- [ ] Editar e excluir funcionam com confirmação.
- [ ] Categoria com transações não pode ser excluída.
- [ ] Não é possível criar duas categorias com mesmo nome e tipo.

### Épico 5 — Transações

**US09. Registrar transações**
Como usuário, quero registrar entradas e saídas para acompanhar meu dinheiro.
*Critérios de aceite*
- [ ] Campos: tipo, conta, categoria, valor, data, descrição.
- [ ] Valor deve ser maior que zero.
- [ ] Só é possível escolher contas e categorias do próprio usuário.
- [ ] A categoria deve ser do mesmo tipo da transação.

**US10. Consultar e filtrar transações**
Como usuário, quero listar e filtrar minhas transações para encontrar lançamentos.
*Critérios de aceite*
- [ ] Lista ordenada da mais recente para a mais antiga, paginada.
- [ ] Filtros por tipo, conta, categoria e período.
- [ ] Entradas em verde e saídas em vermelho.
- [ ] Estado vazio amigável quando não há resultados.

**US11. Editar e excluir transações**
Como usuário, quero corrigir ou remover transações lançadas por engano.
*Critérios de aceite*
- [ ] Editar atualiza saldos e dashboard.
- [ ] Excluir pede confirmação e atualiza saldos.

### Épico 6 — Dashboard

**US12. Ver minha situação financeira**
Como usuário, quero um dashboard com o resumo das minhas finanças.
*Critérios de aceite*
- [ ] Mostra saldo total, entradas do mês e saídas do mês.
- [ ] Mostra saldo de cada conta.
- [ ] Mostra as últimas transações.
- [ ] Mostra estado vazio com orientação quando o usuário ainda não tem dados.

### Épico 7 — Inteligência artificial financeira

**US13. Receber uma análise financeira personalizada**
Como usuário, quero receber uma análise dos meus próprios dados financeiros com dicas práticas, para melhorar minha organização.
*Critérios de aceite*
- [ ] A análise usa apenas dados do próprio usuário (contas, categorias e transações).
- [ ] O texto é gerado em português brasileiro, com valores em reais.
- [ ] A análise fica salva em `AIAnalysis` com data, período analisado e estado.
- [ ] O dashboard mostra a última análise concluída, ou um estado vazio explicativo.
- [ ] Falhas na geração não quebram o dashboard e ficam registradas com `failed` e a mensagem de erro.
- [ ] A análise é disparada apenas pelo Django Command, sem endpoint HTTP.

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

- [ ] `AIAnalysis` migrado e visível no admin, somente leitura.
- [ ] `python manage.py run_finance_analysis --user <email>` gera um registro `completed` com texto em português.
- [ ] Dashboard exibe a última análise concluída e o estado vazio quando não houver.
- [ ] Nenhuma tool aceita usuário como parâmetro.
- [ ] Sem chave configurada, o command falha com mensagem clara e não grava análise.
- [ ] Documentação em `docs/agente-de-ia-financeiro.md` publicada e indexada.

---

### Critério geral de conclusão do projeto

- [ ] Todas as sprints concluídas e todas as subtarefas marcadas.
- [ ] Todos os requisitos funcionais (RF01 a RF30) atendidos.
- [ ] Todos os requisitos não-funcionais (RNF01 a RNF15) atendidos.
- [ ] Nenhuma funcionalidade fora do escopo deste PRD foi implementada.
