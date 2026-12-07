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
| Estilo de código | PEP 8, aspas simples |
| Tailwind | Carregado via CDN no template base para manter o setup simples |

### 4.2 Estrutura de diretórios

```
contiva
├── accounts        # contas bancárias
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

### 4.4 Estrutura de dados

```mermaid
erDiagram
    USER ||--|| PROFILE : possui
    USER ||--o{ ACCOUNT : possui
    USER ||--o{ CATEGORY : possui
    USER ||--o{ TRANSACTION : registra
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

---

## 9. Lista de tarefas

**Convenções:** use `[x]` para marcar tarefas e subtarefas concluídas. Uma tarefa só é marcada quando todas as suas subtarefas estiverem concluídas. Código em inglês, aspas simples, PEP 8, Class Based Views. Textos de interface em português.

---

### Sprint 1 — Setup do projeto

**Objetivo:** projeto Django rodando, com apps criadas e configurações base.

- [x] **1.1 Criar ambiente e projeto**
  - [x] 1.1.1 Criar a pasta `contiva` e o ambiente virtual (`python -m venv venv`).
  - [x] 1.1.2 Ativar o ambiente e instalar Django (`pip install django`).
  - [x] 1.1.3 Criar o projeto com `django-admin startproject core .` para que `manage.py` fique na raiz.
  - [x] 1.1.4 Gerar `requirements.txt` apenas com Django.
  - [x] 1.1.5 Criar `.gitignore` (venv, `__pycache__`, `db.sqlite3`).
  - [x] 1.1.6 Rodar `python manage.py runserver` e confirmar a página inicial do Django.

- [x] **1.2 Criar as apps do projeto**
  - [x] 1.2.1 Criar `users` (`python manage.py startapp users`).
  - [x] 1.2.2 Criar `profiles`.
  - [x] 1.2.3 Criar `accounts`.
  - [x] 1.2.4 Criar `categories`.
  - [x] 1.2.5 Criar `transactions`.
  - [ ] 1.2.6 Manter o `tests.py` de cada app conforme a estrutura inicial, sem escrever testes por enquanto.
  - [ ] 1.2.7 Conferir se a estrutura de diretórios bate com a arquitetura inicial do projeto.

- [ ] **1.3 Configurar `core/settings.py`**
  - [x] 1.3.1 Registrar as 5 apps em `INSTALLED_APPS` usando o caminho da classe de config (ex.: `'users.apps.UsersConfig'`).
  - [ ] 1.3.2 Definir `LANGUAGE_CODE = 'pt-br'`.
  - [ ] 1.3.3 Definir `TIME_ZONE = 'America/Sao_Paulo'`.
  - [ ] 1.3.4 Confirmar `DATABASES` com SQLite padrão.
  - [ ] 1.3.5 Configurar `TEMPLATES['DIRS']` para `BASE_DIR / 'templates'`.
  - [ ] 1.3.6 Criar a pasta `templates/` na raiz do projeto.
  - [ ] 1.3.7 Revisar o arquivo inteiro para usar aspas simples e PEP 8.

- [ ] **1.4 Configurar URLs raiz**
  - [ ] 1.4.1 Em `core/urls.py`, manter `admin/` e preparar os `include` das apps (adicionados nas sprints seguintes).
  - [ ] 1.4.2 Revisar aspas simples e PEP 8.

---

### Sprint 2 — Usuários e autenticação por email

**Objetivo:** cadastro, login e logout funcionando com email.

- [ ] **2.1 Model de usuário customizado**
  - [ ] 2.1.1 Em `users/models.py`, criar `UserManager` herdando de `BaseUserManager` com `create_user` e `create_superuser` usando email.
  - [ ] 2.1.2 Criar `User` herdando de `AbstractUser` com `username = None`.
  - [ ] 2.1.3 Adicionar `email = models.EmailField(unique=True)`.
  - [ ] 2.1.4 Adicionar `created_at` (`auto_now_add=True`) e `updated_at` (`auto_now=True`).
  - [ ] 2.1.5 Definir `USERNAME_FIELD = 'email'` e `REQUIRED_FIELDS = []`.
  - [ ] 2.1.6 Definir `objects = UserManager()`.
  - [ ] 2.1.7 Implementar `__str__` retornando o email.
  - [ ] 2.1.8 Em `settings.py`, definir `AUTH_USER_MODEL = 'users.User'`.
  - [ ] 2.1.9 Gerar a migração (`makemigrations users`) **antes** do primeiro `migrate`.
  - [ ] 2.1.10 Rodar `migrate`.

- [ ] **2.2 Admin de usuários**
  - [ ] 2.2.1 Em `users/admin.py`, registrar `User` com `UserAdmin` customizado (ordenação e busca por email, `fieldsets` sem username).
  - [ ] 2.2.2 Criar superusuário com `createsuperuser` e confirmar acesso ao admin.

- [ ] **2.3 Formulários de usuário**
  - [ ] 2.3.1 Em `users/forms.py`, criar `SignUpForm` herdando de `UserCreationForm` com campos `email`, `password1`, `password2`.
  - [ ] 2.3.2 Criar `EmailAuthenticationForm` herdando de `AuthenticationForm`, com o campo de login rotulado como **Email**.
  - [ ] 2.3.3 Traduzir labels e mensagens de erro para português.

- [ ] **2.4 Views de autenticação**
  - [ ] 2.4.1 Criar `SignUpView` (`CreateView`) que autentica o usuário após o cadastro e redireciona ao dashboard.
  - [ ] 2.4.2 Criar `CustomLoginView` (`LoginView`) usando `EmailAuthenticationForm`, com `redirect_authenticated_user = True`.
  - [ ] 2.4.3 Usar `LogoutView` nativo, com redirecionamento à página pública.
  - [ ] 2.4.4 Em `settings.py`, definir `LOGIN_URL`, `LOGIN_REDIRECT_URL` (dashboard) e `LOGOUT_REDIRECT_URL` (página pública).

- [ ] **2.5 URLs de usuários**
  - [ ] 2.5.1 Criar `users/urls.py` com rotas `cadastro/`, `login/` e `logout/`.
  - [ ] 2.5.2 Incluir `users.urls` em `core/urls.py`.

---

### Sprint 3 — Design system e layout base

**Objetivo:** base visual única para todas as telas.

- [ ] **3.1 Template base**
  - [ ] 3.1.1 Criar `templates/base.html` com `lang='pt-br'`, meta viewport e `{% block title %}`.
  - [ ] 3.1.2 Adicionar o script do Tailwind via CDN.
  - [ ] 3.1.3 Adicionar a fonte Inter (Google Fonts) e configurar `font-sans`.
  - [ ] 3.1.4 Aplicar o gradiente de fundo e as classes do `<body>` conforme o design system.
  - [ ] 3.1.5 Incluir `{% block content %}` dentro de `<main>` com o container padrão.

- [ ] **3.2 Componentes compartilhados**
  - [ ] 3.2.1 Criar `templates/components/navbar.html` (logo, links, botão Sair) para usuário autenticado.
  - [ ] 3.2.2 Criar a variação da navbar para visitante (links **Entrar** e **Cadastre-se**).
  - [ ] 3.2.3 Implementar o menu mobile com alternância da classe `hidden`.
  - [ ] 3.2.4 Marcar o link ativo conforme a rota atual (`request.resolver_match`).
  - [ ] 3.2.5 Criar `templates/components/messages.html` com os estilos de sucesso, erro e alerta.
  - [ ] 3.2.6 Criar `templates/components/form_field.html` (label, input, texto de ajuda e erros).
  - [ ] 3.2.7 Criar `templates/components/page_header.html` (título, subtítulo e botão de ação opcional).
  - [ ] 3.2.8 Criar `templates/components/empty_state.html`.
  - [ ] 3.2.9 Criar `templates/components/pagination.html`.
  - [ ] 3.2.10 Criar `templates/components/confirm_delete.html`.

- [ ] **3.3 Estilo padrão de formulários**
  - [ ] 3.3.1 Em `core/mixins.py`, criar `StyledFormMixin` que injeta as classes Tailwind em todos os widgets no `__init__`.
  - [ ] 3.3.2 Aplicar o mixin em `SignUpForm` e `EmailAuthenticationForm`.

- [ ] **3.4 Telas de login e cadastro**
  - [ ] 3.4.1 Criar `templates/users/login.html` usando o cartão e os componentes padrão.
  - [ ] 3.4.2 Criar `templates/users/signup.html`.
  - [ ] 3.4.3 Adicionar links cruzados (“Já tem conta? Entrar” e “Não tem conta? Cadastre-se”).
  - [ ] 3.4.4 Validar visualmente em mobile e desktop.

---

### Sprint 4 — Site público e dashboard inicial

**Objetivo:** página de apresentação pública e dashboard acessível após o login.

- [ ] **4.1 Mixin de acesso**
  - [ ] 4.1.1 Em `core/mixins.py`, criar `UserOwnedMixin` que filtra `get_queryset()` por `request.user` e atribui `form.instance.user` no `form_valid`.
  - [ ] 4.1.2 Usar `LoginRequiredMixin` nativo nas views internas.

- [ ] **4.2 Página pública**
  - [ ] 4.2.1 Criar `HomeView` (`TemplateView`) em `core/views.py` que redireciona usuários autenticados ao dashboard.
  - [ ] 4.2.2 Criar `templates/core/home.html` estendendo `base.html`.
  - [ ] 4.2.3 Seção hero com título em gradiente, texto de apresentação e botões **Cadastre-se** e **Entrar**.
  - [ ] 4.2.4 Seção de benefícios com 3 cartões (contas, categorias, transações), em grid responsivo.
  - [ ] 4.2.5 Seção final com chamada para ação **Cadastre-se**.
  - [ ] 4.2.6 Rodapé simples com o nome do produto.
  - [ ] 4.2.7 Configurar a rota `/` em `core/urls.py`.

- [ ] **4.3 Dashboard (estrutura)**
  - [ ] 4.3.1 Criar `DashboardView` (`LoginRequiredMixin` + `TemplateView`) em `core/views.py`.
  - [ ] 4.3.2 Criar `templates/core/dashboard.html` com `page_header` e grid de cartões.
  - [ ] 4.3.3 Configurar a rota `/dashboard/`.
  - [ ] 4.3.4 Exibir temporariamente cartões com valores zerados.
  - [ ] 4.3.5 Testar o fluxo completo: visitante → cadastro → dashboard → sair → login → dashboard.

---

### Sprint 5 — Perfis

**Objetivo:** perfil criado automaticamente e editável.

- [ ] **5.1 Model**
  - [ ] 5.1.1 Em `profiles/models.py`, criar `Profile` com `user` (`OneToOneField`, `related_name='profile'`), `full_name`, `phone`, `created_at`, `updated_at`.
  - [ ] 5.1.2 Implementar `__str__`.
  - [ ] 5.1.3 Gerar a migração e rodar `migrate`.
  - [ ] 5.1.4 Registrar em `profiles/admin.py`.

- [ ] **5.2 Signal**
  - [ ] 5.2.1 Criar `profiles/signals.py` com `post_save` de `User` que cria o `Profile` quando `created=True`.
  - [ ] 5.2.2 Importar os signals no método `ready()` de `profiles/apps.py`.
  - [ ] 5.2.3 Criar usuários existentes sem perfil via shell, se houver (ex.: o superusuário).

- [ ] **5.3 Telas**
  - [ ] 5.3.1 Criar `ProfileDetailView` (`DetailView` com `get_object` retornando o perfil do usuário logado).
  - [ ] 5.3.2 Criar `ProfileForm` com `StyledFormMixin` (campos `full_name` e `phone`).
  - [ ] 5.3.3 Criar `ProfileUpdateView` (`UpdateView`) com mensagem de sucesso em português.
  - [ ] 5.3.4 Criar `templates/profiles/profile_detail.html` e `profile_form.html`.
  - [ ] 5.3.5 Criar `profiles/urls.py` e incluir em `core/urls.py`.
  - [ ] 5.3.6 Adicionar o link **Perfil** na navbar.

---

### Sprint 6 — Contas bancárias

**Objetivo:** CRUD completo de contas com saldo.

- [ ] **6.1 Model**
  - [ ] 6.1.1 Em `accounts/models.py`, criar `Account` com `user` (FK), `name`, `account_type` (choices: corrente, poupança, carteira, investimento), `bank_name` (opcional), `initial_balance` (`DecimalField`, 2 casas), `is_active`, `created_at`, `updated_at`.
  - [ ] 6.1.2 Definir as choices de `account_type` com valores em inglês e rótulos em português.
  - [ ] 6.1.3 Implementar a propriedade `current_balance` (saldo inicial + entradas − saídas, usando `Sum` do ORM; retornar o saldo inicial enquanto não houver transações).
  - [ ] 6.1.4 Implementar `__str__` e `Meta.ordering = ['name']`.
  - [ ] 6.1.5 Gerar a migração e rodar `migrate`.
  - [ ] 6.1.6 Registrar em `accounts/admin.py`.

- [ ] **6.2 Formulário**
  - [ ] 6.2.1 Criar `AccountForm` (`ModelForm`) com `StyledFormMixin` e campos `name`, `account_type`, `bank_name`, `initial_balance`, `is_active`.
  - [ ] 6.2.2 Traduzir labels para português.

- [ ] **6.3 Views**
  - [ ] 6.3.1 Criar `AccountListView` (`ListView`) com `UserOwnedMixin`.
  - [ ] 6.3.2 Criar `AccountCreateView` com mensagem de sucesso.
  - [ ] 6.3.3 Criar `AccountUpdateView` com mensagem de sucesso.
  - [ ] 6.3.4 Criar `AccountDeleteView` capturando `ProtectedError` e exibindo mensagem de erro em português.
  - [ ] 6.3.5 Criar `accounts/urls.py` (`app_name = 'accounts'`) e incluir em `core/urls.py`.

- [ ] **6.4 Templates**
  - [ ] 6.4.1 Criar `templates/accounts/account_list.html` com grid de cartões mostrando nome, tipo, banco e saldo.
  - [ ] 6.4.2 Aplicar cor verde/vermelha ao saldo positivo/negativo.
  - [ ] 6.4.3 Criar `templates/accounts/account_form.html` (usado em criar e editar).
  - [ ] 6.4.4 Criar `templates/accounts/account_confirm_delete.html`.
  - [ ] 6.4.5 Estado vazio com botão **Nova conta**.
  - [ ] 6.4.6 Adicionar o link **Contas** na navbar.
  - [ ] 6.4.7 Validar manualmente que um usuário não acessa contas de outro (testar URL direta).

---

### Sprint 7 — Categorias

**Objetivo:** CRUD completo de categorias de entrada e saída.

- [ ] **7.1 Model**
  - [ ] 7.1.1 Em `categories/models.py`, criar `Category` com `user` (FK), `name`, `category_type` (choices: entrada, saída), `created_at`, `updated_at`.
  - [ ] 7.1.2 Adicionar `UniqueConstraint` em (`user`, `name`, `category_type`).
  - [ ] 7.1.3 Implementar `__str__` e `Meta.ordering = ['name']`.
  - [ ] 7.1.4 Gerar a migração e rodar `migrate`.
  - [ ] 7.1.5 Registrar em `categories/admin.py`.

- [ ] **7.2 Formulário**
  - [ ] 7.2.1 Criar `CategoryForm` com `StyledFormMixin` e campos `name` e `category_type`.
  - [ ] 7.2.2 Tratar o erro de duplicidade com mensagem em português (usuário vem de `request.user`, então validar em `clean()` ou no `form_valid`).

- [ ] **7.3 Views**
  - [ ] 7.3.1 Criar `CategoryListView` com `UserOwnedMixin`.
  - [ ] 7.3.2 Criar `CategoryCreateView`.
  - [ ] 7.3.3 Criar `CategoryUpdateView`.
  - [ ] 7.3.4 Criar `CategoryDeleteView` capturando `ProtectedError`.
  - [ ] 7.3.5 Criar `categories/urls.py` e incluir em `core/urls.py`.

- [ ] **7.4 Templates**
  - [ ] 7.4.1 Criar `templates/categories/category_list.html` em tabela com badge de tipo (entrada/saída).
  - [ ] 7.4.2 Criar `category_form.html`.
  - [ ] 7.4.3 Criar `category_confirm_delete.html`.
  - [ ] 7.4.4 Estado vazio com botão **Nova categoria**.
  - [ ] 7.4.5 Adicionar o link **Categorias** na navbar.

---

### Sprint 8 — Transações

**Objetivo:** CRUD de transações com filtros e paginação.

- [ ] **8.1 Model**
  - [ ] 8.1.1 Em `transactions/models.py`, criar `Transaction` com `user` (FK), `account` (FK, `PROTECT`), `category` (FK, `PROTECT`), `transaction_type` (choices: entrada, saída), `amount` (`DecimalField`, 2 casas), `date`, `description`, `created_at`, `updated_at`.
  - [ ] 8.1.2 Adicionar validador de valor mínimo (`amount > 0`).
  - [ ] 8.1.3 Implementar `clean()` garantindo que o tipo da categoria seja igual ao tipo da transação.
  - [ ] 8.1.4 Implementar `__str__` e `Meta.ordering = ['-date', '-created_at']`.
  - [ ] 8.1.5 Gerar a migração e rodar `migrate`.
  - [ ] 8.1.6 Registrar em `transactions/admin.py`.
  - [ ] 8.1.7 Confirmar que `Account.current_balance` já reflete as transações.

- [ ] **8.2 Formulário**
  - [ ] 8.2.1 Criar `TransactionForm` com `StyledFormMixin` e campos `transaction_type`, `account`, `category`, `amount`, `date`, `description`.
  - [ ] 8.2.2 Receber `user` no `__init__` para limitar os querysets de `account` e `category` ao usuário.
  - [ ] 8.2.3 Usar `DateInput` com `type='date'`.
  - [ ] 8.2.4 Validar a coerência entre tipo da transação e tipo da categoria com mensagem em português.

- [ ] **8.3 Filtros**
  - [ ] 8.3.1 Criar `TransactionFilterForm` (`forms.Form`, método GET) com tipo, conta, categoria, data inicial e data final, todos opcionais.
  - [ ] 8.3.2 Limitar contas e categorias do filtro ao usuário.

- [ ] **8.4 Views**
  - [ ] 8.4.1 Criar `TransactionListView` com `UserOwnedMixin`, `paginate_by = 10` e aplicação dos filtros no `get_queryset()`.
  - [ ] 8.4.2 Enviar o formulário de filtro e o texto dos filtros ativos no contexto.
  - [ ] 8.4.3 Criar `TransactionCreateView` passando `user` ao form.
  - [ ] 8.4.4 Criar `TransactionUpdateView` passando `user` ao form.
  - [ ] 8.4.5 Criar `TransactionDeleteView` com mensagem de sucesso.
  - [ ] 8.4.6 Criar `transactions/urls.py` e incluir em `core/urls.py`.

- [ ] **8.5 Templates**
  - [ ] 8.5.1 Criar `templates/transactions/transaction_list.html` com formulário de filtros em grid responsivo.
  - [ ] 8.5.2 Tabela com data, descrição, categoria, conta, badge de tipo e valor colorido.
  - [ ] 8.5.3 Incluir `components/pagination.html` preservando os parâmetros de filtro na query string.
  - [ ] 8.5.4 Estado vazio com botão **Nova transação**.
  - [ ] 8.5.5 Criar `transaction_form.html` e `transaction_confirm_delete.html`.
  - [ ] 8.5.6 Adicionar o link **Transações** na navbar.
  - [ ] 8.5.7 Validar manualmente o isolamento de dados entre usuários.

---

### Sprint 9 — Dashboard completo

**Objetivo:** consolidar as informações financeiras do usuário.

- [ ] **9.1 Dados do dashboard**
  - [ ] 9.1.1 Em `DashboardView.get_context_data`, calcular o saldo total (soma dos saldos das contas ativas do usuário).
  - [ ] 9.1.2 Calcular o total de entradas do mês corrente.
  - [ ] 9.1.3 Calcular o total de saídas do mês corrente.
  - [ ] 9.1.4 Buscar as 5 últimas transações.
  - [ ] 9.1.5 Buscar as contas do usuário com saldo atual.

- [ ] **9.2 Interface**
  - [ ] 9.2.1 Cartão **Saldo total** com gradiente de destaque.
  - [ ] 9.2.2 Cartão **Entradas do mês** em verde.
  - [ ] 9.2.3 Cartão **Saídas do mês** em vermelho.
  - [ ] 9.2.4 Lista **Minhas contas** com saldo por conta.
  - [ ] 9.2.5 Tabela **Últimas transações** com link **Ver todas**.
  - [ ] 9.2.6 Botões de atalho **Nova transação** e **Nova conta**.
  - [ ] 9.2.7 Estado vazio orientando o usuário a cadastrar a primeira conta.
  - [ ] 9.2.8 Formatar valores em reais (`R$ 1.234,56`) com `localize`/`floatformat`.

- [ ] **9.3 Revisão visual e funcional**
  - [ ] 9.3.1 Revisar todas as telas em 320 px, 768 px e 1280 px.
  - [ ] 9.3.2 Conferir que todos os textos da interface estão em português.
  - [ ] 9.3.3 Conferir que todas as telas usam os mesmos componentes e o mesmo padrão visual.
  - [ ] 9.3.4 Revisar o código inteiro: aspas simples, PEP 8, nomes em inglês.
  - [ ] 9.3.5 Percorrer manualmente todos os fluxos do flowchart da seção 2.2.

---

### Sprint 10 — Testes (sprint final)

**Objetivo:** cobrir as regras principais com testes automatizados.

- [ ] **10.1 Testes de usuários**
  - [ ] 10.1.1 Criar usuário com email e senha.
  - [ ] 10.1.2 Impedir email duplicado.
  - [ ] 10.1.3 Login por email com credenciais válidas e inválidas.
  - [ ] 10.1.4 Cadastro cria perfil automaticamente (signal).

- [ ] **10.2 Testes de contas e categorias**
  - [ ] 10.2.1 CRUD de contas do próprio usuário.
  - [ ] 10.2.2 Cálculo de `current_balance`.
  - [ ] 10.2.3 Usuário não acessa conta de outro usuário (404).
  - [ ] 10.2.4 CRUD de categorias e restrição de duplicidade.
  - [ ] 10.2.5 Bloqueio de exclusão com transações vinculadas.

- [ ] **10.3 Testes de transações**
  - [ ] 10.3.1 Criar transação válida.
  - [ ] 10.3.2 Rejeitar valor menor ou igual a zero.
  - [ ] 10.3.3 Rejeitar categoria de tipo diferente.
  - [ ] 10.3.4 Filtros por tipo, conta, categoria e período.
  - [ ] 10.3.5 Isolamento entre usuários.

- [ ] **10.4 Testes de dashboard e acesso**
  - [ ] 10.4.1 Totais do dashboard calculados corretamente.
  - [ ] 10.4.2 Rotas internas redirecionam para login sem autenticação.
  - [ ] 10.4.3 Usuário autenticado é redirecionado da página pública ao dashboard.
  - [ ] 10.4.4 Rodar `python manage.py test` e corrigir falhas.

---

### Sprint 11 — Docker (sprint final)

**Objetivo:** empacotar o projeto para execução em container.

- [ ] **11.1 Imagem**
  - [ ] 11.1.1 Criar `Dockerfile` com imagem Python slim, instalação de `requirements.txt` e `CMD` para `runserver`.
  - [ ] 11.1.2 Criar `.dockerignore`.

- [ ] **11.2 Compose**
  - [ ] 11.2.1 Criar `docker-compose.yml` com um único serviço `web`.
  - [ ] 11.2.2 Mapear a porta 8000 e montar volume para persistir o `db.sqlite3`.
  - [ ] 11.2.3 Executar `migrate` na inicialização.

- [ ] **11.3 Validação**
  - [ ] 11.3.1 Subir com `docker compose up` e percorrer os fluxos principais.
  - [ ] 11.3.2 Documentar os comandos de execução no `README.md`.

---

### Critério geral de conclusão do projeto

- [ ] Todas as sprints concluídas e todas as subtarefas marcadas.
- [ ] Todos os requisitos funcionais (RF01 a RF25) atendidos.
- [ ] Todos os requisitos não-funcionais (RNF01 a RNF15) atendidos.
- [ ] Nenhuma funcionalidade fora do escopo deste PRD foi implementada.
