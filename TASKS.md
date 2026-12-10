## Lista de tarefas

**Convenções:** use `[x]` para marcar tarefas e subtarefas concluídas. Uma tarefa só é marcada quando todas as suas subtarefas estiverem concluídas. Código em inglês, aspas simples, PEP 8, Class Based Views. Textos de interface em português.

---

### [x] Sprint 1 — Setup do projeto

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
  - [x] 1.2.6 Manter o `tests.py` de cada app conforme a estrutura inicial, sem escrever testes por enquanto.
  - [x] 1.2.7 Conferir se a estrutura de diretórios bate com a arquitetura inicial do projeto.

- [x] **1.3 Configurar `core/settings.py`**
  - [x] 1.3.1 Registrar as 5 apps em `INSTALLED_APPS` usando o caminho da classe de config (ex.: `'users.apps.UsersConfig'`).
  - [x] 1.3.2 Definir `LANGUAGE_CODE = 'pt-br'`.
  - [x] 1.3.3 Definir `TIME_ZONE = 'America/Sao_Paulo'`.
  - [x] 1.3.4 Confirmar `DATABASES` com SQLite padrão.
  - [x] 1.3.5 Configurar `TEMPLATES['DIRS']` para `BASE_DIR / 'templates'`.
  - [x] 1.3.6 Criar a pasta `templates/` na raiz do projeto.
  - [x] 1.3.7 Revisar o arquivo inteiro para usar aspas simples e PEP 8.

- [x] **1.4 Configurar URLs raiz**
  - [x] 1.4.1 Em `core/urls.py`, manter `admin/` e preparar os `include` das apps (adicionados nas sprints seguintes).
  - [x] 1.4.2 Revisar aspas simples e PEP 8.

---

### [x] Sprint 2 — Usuários e autenticação por email

**Objetivo:** cadastro, login e logout funcionando com email.

- [x] **2.1 Model de usuário customizado**
  - [x] 2.1.1 Em `users/models.py`, criar `UserManager` herdando de `BaseUserManager` com `create_user` e `create_superuser` usando email.
  - [x] 2.1.2 Criar `User` herdando de `AbstractUser` com `username = None`.
  - [x] 2.1.3 Adicionar `email = models.EmailField(unique=True)`.
  - [x] 2.1.4 Adicionar `created_at` (`auto_now_add=True`) e `updated_at` (`auto_now=True`).
  - [x] 2.1.5 Definir `USERNAME_FIELD = 'email'` e `REQUIRED_FIELDS = []`.
  - [x] 2.1.6 Definir `objects = UserManager()`.
  - [x] 2.1.7 Implementar `__str__` retornando o email.
  - [x] 2.1.8 Em `settings.py`, definir `AUTH_USER_MODEL = 'users.User'`.
  - [x] 2.1.9 Gerar a migração (`makemigrations users`) **antes** do primeiro `migrate`.
  - [x] 2.1.10 Rodar `migrate`.

- [x] **2.2 Admin de usuários**
  - [x] 2.2.1 Em `users/admin.py`, registrar `User` com `UserAdmin` customizado (ordenação e busca por email, `fieldsets` sem username).
  - [x] 2.2.2 Criar superusuário com `createsuperuser` e confirmar acesso ao admin.

- [x] **2.3 Formulários de usuário**
  - [x] 2.3.1 Em `users/forms.py`, criar `SignUpForm` herdando de `UserCreationForm` com campos `email`, `password1`, `password2`.
  - [x] 2.3.2 Criar `EmailAuthenticationForm` herdando de `AuthenticationForm`, com o campo de login rotulado como **Email**.
  - [x] 2.3.3 Traduzir labels e mensagens de erro para português.

- [x] **2.4 Views de autenticação**
  - [x] 2.4.1 Criar `SignUpView` (`CreateView`) que autentica o usuário após o cadastro e redireciona ao dashboard.
  - [x] 2.4.2 Criar `CustomLoginView` (`LoginView`) usando `EmailAuthenticationForm`, com `redirect_authenticated_user = True`.
  - [x] 2.4.3 Usar `LogoutView` nativo, com redirecionamento à página pública.
  - [x] 2.4.4 Em `settings.py`, definir `LOGIN_URL`, `LOGIN_REDIRECT_URL` (dashboard) e `LOGOUT_REDIRECT_URL` (página pública).

- [x] **2.5 URLs de usuários**
  - [x] 2.5.1 Criar `users/urls.py` com rotas `cadastro/`, `login/` e `logout/`.
  - [x] 2.5.2 Incluir `users.urls` em `core/urls.py`.

---

### [x] Sprint 3 — Design system e layout base

**Objetivo:** base visual única para todas as telas.

- [x] **3.1 Template base**
  - [x] 3.1.1 Criar `templates/base.html` com `lang='pt-br'`, meta viewport e `{% block title %}`.
  - [x] 3.1.2 Adicionar o script do Tailwind via CDN.
  - [x] 3.1.3 Adicionar a fonte Inter (Google Fonts) e configurar `font-sans`.
  - [x] 3.1.4 Aplicar o gradiente de fundo e as classes do `<body>` conforme o design system.
  - [x] 3.1.5 Incluir `{% block content %}` dentro de `<main>` com o container padrão.

- [x] **3.2 Componentes compartilhados**
  - [x] 3.2.1 Criar `templates/components/navbar.html` (logo, links, botão Sair) para usuário autenticado.
  - [x] 3.2.2 Criar a variação da navbar para visitante (links **Entrar** e **Cadastre-se**).
  - [x] 3.2.3 Implementar o menu mobile com alternância da classe `hidden`.
  - [x] 3.2.4 Marcar o link ativo conforme a rota atual (`request.resolver_match`).
  - [x] 3.2.5 Criar `templates/components/messages.html` com os estilos de sucesso, erro e alerta.
  - [x] 3.2.6 Criar `templates/components/form_field.html` (label, input, texto de ajuda e erros).
  - [x] 3.2.7 Criar `templates/components/page_header.html` (título, subtítulo e botão de ação opcional).
  - [x] 3.2.8 Criar `templates/components/empty_state.html`.
  - [x] 3.2.9 Criar `templates/components/pagination.html`.
  - [x] 3.2.10 Criar `templates/components/confirm_delete.html`.

- [x] **3.3 Estilo padrão de formulários**
  - [x] 3.3.1 Em `core/mixins.py`, criar `StyledFormMixin` que injeta as classes Tailwind em todos os widgets no `__init__`.
  - [x] 3.3.2 Aplicar o mixin em `SignUpForm` e `EmailAuthenticationForm`.

- [x] **3.4 Telas de login e cadastro**
  - [x] 3.4.1 Criar `templates/users/login.html` usando o cartão e os componentes padrão.
  - [x] 3.4.2 Criar `templates/users/signup.html`.
  - [x] 3.4.3 Adicionar links cruzados (“Já tem conta? Entrar” e “Não tem conta? Cadastre-se”).
  - [x] 3.4.4 Validar visualmente em mobile e desktop.

---

### [x] Sprint 4 — Site público e dashboard inicial

**Objetivo:** página de apresentação pública e dashboard acessível após o login.

- [x] **4.1 Mixin de acesso**
  - [x] 4.1.1 Em `core/mixins.py`, criar `UserOwnedMixin` que filtra `get_queryset()` por `request.user` e atribui `form.instance.user` no `form_valid`.
  - [x] 4.1.2 Usar `LoginRequiredMixin` nativo nas views internas.

- [x] **4.2 Página pública**
  - [x] 4.2.1 Criar `HomeView` (`TemplateView`) em `core/views.py` que redireciona usuários autenticados ao dashboard.
  - [x] 4.2.2 Criar `templates/core/home.html` estendendo `base.html`.
  - [x] 4.2.3 Seção hero com título em gradiente, texto de apresentação e botões **Cadastre-se** e **Entrar**.
  - [x] 4.2.4 Seção de benefícios com 3 cartões (contas, categorias, transações), em grid responsivo.
  - [x] 4.2.5 Seção final com chamada para ação **Cadastre-se**.
  - [x] 4.2.6 Rodapé simples com o nome do produto.
  - [x] 4.2.7 Configurar a rota `/` em `core/urls.py`.

- [x] **4.3 Dashboard (estrutura)**
  - [x] 4.3.1 Criar `DashboardView` (`LoginRequiredMixin` + `TemplateView`) em `core/views.py`.
  - [x] 4.3.2 Criar `templates/core/dashboard.html` com `page_header` e grid de cartões.
  - [x] 4.3.3 Configurar a rota `/dashboard/`.
  - [x] 4.3.4 Exibir temporariamente cartões com valores zerados.
  - [x] 4.3.5 Testar o fluxo completo: visitante → cadastro → dashboard → sair → login → dashboard.

---

### [x] Sprint 5 — Perfis

**Objetivo:** perfil criado automaticamente e editável.

- [x] **5.1 Model**
  - [x] 5.1.1 Em `profiles/models.py`, criar `Profile` com `user` (`OneToOneField`, `related_name='profile'`), `full_name`, `phone`, `created_at`, `updated_at`.
  - [x] 5.1.2 Implementar `__str__`.
  - [x] 5.1.3 Gerar a migração e rodar `migrate`.
  - [x] 5.1.4 Registrar em `profiles/admin.py`.

- [x] **5.2 Signal**
  - [x] 5.2.1 Criar `profiles/signals.py` com `post_save` de `User` que cria o `Profile` quando `created=True`.
  - [x] 5.2.2 Importar os signals no método `ready()` de `profiles/apps.py`.
  - [x] 5.2.3 Criar usuários existentes sem perfil via shell, se houver (ex.: o superusuário).

- [x] **5.3 Telas**
  - [x] 5.3.1 Criar `ProfileDetailView` (`DetailView` com `get_object` retornando o perfil do usuário logado).
  - [x] 5.3.2 Criar `ProfileForm` com `StyledFormMixin` (campos `full_name` e `phone`).
  - [x] 5.3.3 Criar `ProfileUpdateView` (`UpdateView`) com mensagem de sucesso em português.
  - [x] 5.3.4 Criar `templates/profiles/profile_detail.html` e `profile_form.html`.
  - [x] 5.3.5 Criar `profiles/urls.py` e incluir em `core/urls.py`.
  - [x] 5.3.6 Adicionar o link **Perfil** na navbar.

---

### [x] Sprint 6 — Contas bancárias

**Objetivo:** CRUD completo de contas com saldo.

- [x] **6.1 Model**
  - [x] 6.1.1 Em `accounts/models.py`, criar `Account` com `user` (FK), `name`, `account_type` (choices: corrente, poupança, carteira, investimento), `bank_name` (opcional), `initial_balance` (`DecimalField`, 2 casas), `is_active`, `created_at`, `updated_at`.
  - [x] 6.1.2 Definir as choices de `account_type` com valores em inglês e rótulos em português.
  - [x] 6.1.3 Implementar a propriedade `current_balance` (saldo inicial + entradas − saídas, usando `Sum` do ORM; retornar o saldo inicial enquanto não houver transações).
  - [x] 6.1.4 Implementar `__str__` e `Meta.ordering = ['name']`.
  - [x] 6.1.5 Gerar a migração e rodar `migrate`.
  - [x] 6.1.6 Registrar em `accounts/admin.py`.

- [x] **6.2 Formulário**
  - [x] 6.2.1 Criar `AccountForm` (`ModelForm`) com `StyledFormMixin` e campos `name`, `account_type`, `bank_name`, `initial_balance`, `is_active`.
  - [x] 6.2.2 Traduzir labels para português.

- [x] **6.3 Views**
  - [x] 6.3.1 Criar `AccountListView` (`ListView`) com `UserOwnedMixin`.
  - [x] 6.3.2 Criar `AccountCreateView` com mensagem de sucesso.
  - [x] 6.3.3 Criar `AccountUpdateView` com mensagem de sucesso.
  - [x] 6.3.4 Criar `AccountDeleteView` capturando `ProtectedError` e exibindo mensagem de erro em português.
  - [x] 6.3.5 Criar `accounts/urls.py` (`app_name = 'accounts'`) e incluir em `core/urls.py`.

- [x] **6.4 Templates**
  - [x] 6.4.1 Criar `templates/accounts/account_list.html` com grid de cartões mostrando nome, tipo, banco e saldo.
  - [x] 6.4.2 Aplicar cor verde/vermelha ao saldo positivo/negativo.
  - [x] 6.4.3 Criar `templates/accounts/account_form.html` (usado em criar e editar).
  - [x] 6.4.4 Criar `templates/accounts/account_confirm_delete.html`.
  - [x] 6.4.5 Estado vazio com botão **Nova conta**.
  - [x] 6.4.6 Adicionar o link **Contas** na navbar.
  - [x] 6.4.7 Validar manualmente que um usuário não acessa contas de outro (testar URL direta).

---

### [x] Sprint 7 — Categorias

**Objetivo:** CRUD completo de categorias de entrada e saída.

- [x] **7.1 Model**
  - [x] 7.1.1 Em `categories/models.py`, criar `Category` com `user` (FK), `name`, `category_type` (choices: entrada, saída), `created_at`, `updated_at`.
  - [x] 7.1.2 Adicionar `UniqueConstraint` em (`user`, `name`, `category_type`).
  - [x] 7.1.3 Implementar `__str__` e `Meta.ordering = ['name']`.
  - [x] 7.1.4 Gerar a migração e rodar `migrate`.
  - [x] 7.1.5 Registrar em `categories/admin.py`.

- [x] **7.2 Formulário**
  - [x] 7.2.1 Criar `CategoryForm` com `StyledFormMixin` e campos `name` e `category_type`.
  - [x] 7.2.2 Tratar o erro de duplicidade com mensagem em português (usuário vem de `request.user`, então validar em `clean()` ou no `form_valid`).

- [x] **7.3 Views**
  - [x] 7.3.1 Criar `CategoryListView` com `UserOwnedMixin`.
  - [x] 7.3.2 Criar `CategoryCreateView`.
  - [x] 7.3.3 Criar `CategoryUpdateView`.
  - [x] 7.3.4 Criar `CategoryDeleteView` capturando `ProtectedError`.
  - [x] 7.3.5 Criar `categories/urls.py` e incluir em `core/urls.py`.

- [x] **7.4 Templates**
  - [x] 7.4.1 Criar `templates/categories/category_list.html` em tabela com badge de tipo (entrada/saída).
  - [x] 7.4.2 Criar `category_form.html`.
  - [x] 7.4.3 Criar `category_confirm_delete.html`.
  - [x] 7.4.4 Estado vazio com botão **Nova categoria**.
  - [x] 7.4.5 Adicionar o link **Categorias** na navbar.

---

### [x] Sprint 8 — Transações

**Objetivo:** CRUD de transações com filtros e paginação.

- [x] **8.1 Model**
  - [x] 8.1.1 Em `transactions/models.py`, criar `Transaction` com `user` (FK), `account` (FK, `PROTECT`), `category` (FK, `PROTECT`), `transaction_type` (choices: entrada, saída), `amount` (`DecimalField`, 2 casas), `date`, `description`, `created_at`, `updated_at`.
  - [x] 8.1.2 Adicionar validador de valor mínimo (`amount > 0`).
  - [x] 8.1.3 Implementar `clean()` garantindo que o tipo da categoria seja igual ao tipo da transação.
  - [x] 8.1.4 Implementar `__str__` e `Meta.ordering = ['-date', '-created_at']`.
  - [x] 8.1.5 Gerar a migração e rodar `migrate`.
  - [x] 8.1.6 Registrar em `transactions/admin.py`.
  - [x] 8.1.7 Confirmar que `Account.current_balance` já reflete as transações.

- [x] **8.2 Formulário**
  - [x] 8.2.1 Criar `TransactionForm` com `StyledFormMixin` e campos `transaction_type`, `account`, `category`, `amount`, `date`, `description`.
  - [x] 8.2.2 Receber `user` no `__init__` para limitar os querysets de `account` e `category` ao usuário.
  - [x] 8.2.3 Usar `DateInput` com `type='date'`.
  - [x] 8.2.4 Validar a coerência entre tipo da transação e tipo da categoria com mensagem em português.

- [x] **8.3 Filtros**
  - [x] 8.3.1 Criar `TransactionFilterForm` (`forms.Form`, método GET) com tipo, conta, categoria, data inicial e data final, todos opcionais.
  - [x] 8.3.2 Limitar contas e categorias do filtro ao usuário.

- [x] **8.4 Views**
  - [x] 8.4.1 Criar `TransactionListView` com `UserOwnedMixin`, `paginate_by = 10` e aplicação dos filtros no `get_queryset()`.
  - [x] 8.4.2 Enviar o formulário de filtro e o texto dos filtros ativos no contexto.
  - [x] 8.4.3 Criar `TransactionCreateView` passando `user` ao form.
  - [x] 8.4.4 Criar `TransactionUpdateView` passando `user` ao form.
  - [x] 8.4.5 Criar `TransactionDeleteView` com mensagem de sucesso.
  - [x] 8.4.6 Criar `transactions/urls.py` e incluir em `core/urls.py`.

- [x] **8.5 Templates**
  - [x] 8.5.1 Criar `templates/transactions/transaction_list.html` com formulário de filtros em grid responsivo.
  - [x] 8.5.2 Tabela com data, descrição, categoria, conta, badge de tipo e valor colorido.
  - [x] 8.5.3 Incluir `components/pagination.html` preservando os parâmetros de filtro na query string.
  - [x] 8.5.4 Estado vazio com botão **Nova transação**.
  - [x] 8.5.5 Criar `transaction_form.html` e `transaction_confirm_delete.html`.
  - [x] 8.5.6 Adicionar o link **Transações** na navbar.
  - [x] 8.5.7 Validar manualmente o isolamento de dados entre usuários.

---

### [x] Sprint 9 — Dashboard completo

**Objetivo:** consolidar as informações financeiras do usuário.

- [x] **9.1 Dados do dashboard**
  - [x] 9.1.1 Em `DashboardView.get_context_data`, calcular o saldo total (soma dos saldos das contas ativas do usuário).
  - [x] 9.1.2 Calcular o total de entradas do mês corrente.
  - [x] 9.1.3 Calcular o total de saídas do mês corrente.
  - [x] 9.1.4 Buscar as 5 últimas transações.
  - [x] 9.1.5 Buscar as contas do usuário com saldo atual.

- [x] **9.2 Interface**
  - [x] 9.2.1 Cartão **Saldo total** com gradiente de destaque.
  - [x] 9.2.2 Cartão **Entradas do mês** em verde.
  - [x] 9.2.3 Cartão **Saídas do mês** em vermelho.
  - [x] 9.2.4 Lista **Minhas contas** com saldo por conta.
  - [x] 9.2.5 Tabela **Últimas transações** com link **Ver todas**.
  - [x] 9.2.6 Botões de atalho **Nova transação** e **Nova conta**.
  - [x] 9.2.7 Estado vazio orientando o usuário a cadastrar a primeira conta.
  - [x] 9.2.8 Formatar valores em reais (`R$ 1.234,56`) com `localize`/`floatformat`.

- [x] **9.3 Revisão visual e funcional**
  - [x] 9.3.1 Revisar todas as telas em 320 px, 768 px e 1280 px.
  - [x] 9.3.2 Conferir que todos os textos da interface estão em português.
  - [x] 9.3.3 Conferir que todas as telas usam os mesmos componentes e o mesmo padrão visual.
  - [x] 9.3.4 Revisar o código inteiro: aspas simples, PEP 8, nomes em inglês.
  - [x] 9.3.5 Percorrer manualmente todos os fluxos do flowchart da seção 2.2.

---

### [x] Sprint 10 — Testes (sprint final)

**Objetivo:** cobrir as regras principais com testes automatizados.

- [x] **10.1 Testes de usuários**
  - [x] 10.1.1 Criar usuário com email e senha.
  - [x] 10.1.2 Impedir email duplicado.
  - [x] 10.1.3 Login por email com credenciais válidas e inválidas.
  - [x] 10.1.4 Cadastro cria perfil automaticamente (signal).

- [x] **10.2 Testes de contas e categorias**
  - [x] 10.2.1 CRUD de contas do próprio usuário.
  - [x] 10.2.2 Cálculo de `current_balance`.
  - [x] 10.2.3 Usuário não acessa conta de outro usuário (404).
  - [x] 10.2.4 CRUD de categorias e restrição de duplicidade.
  - [x] 10.2.5 Bloqueio de exclusão com transações vinculadas.

- [x] **10.3 Testes de transações**
  - [x] 10.3.1 Criar transação válida.
  - [x] 10.3.2 Rejeitar valor menor ou igual a zero.
  - [x] 10.3.3 Rejeitar categoria de tipo diferente.
  - [x] 10.3.4 Filtros por tipo, conta, categoria e período.
  - [x] 10.3.5 Isolamento entre usuários.

- [x] **10.4 Testes de dashboard e acesso**
  - [x] 10.4.1 Totais do dashboard calculados corretamente.
  - [x] 10.4.2 Rotas internas redirecionam para login sem autenticação.
  - [x] 10.4.3 Usuário autenticado é redirecionado da página pública ao dashboard.
  - [x] 10.4.4 Rodar `python manage.py test` e corrigir falhas.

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
