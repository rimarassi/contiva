# Design system

> Padrão visual definido no [PRD](../PRD.md). Ainda não há templates implementados; estas regras devem ser aplicadas quando as telas forem criadas.

## Identidade visual

Estética moderna, com fundo escuro, gradientes suaves em violeta, índigo e ciano, cartões levemente translúcidos e cantos arredondados.

## Paleta de cores

| Função | Classe Tailwind |
|--------|-----------------|
| Fundo da página | `bg-slate-950` |
| Fundo de cartões | `bg-slate-900/70` |
| Fundo de inputs | `bg-slate-800` |
| Borda | `border-slate-700` |
| Primária (início do gradiente) | `from-violet-600` |
| Primária (fim do gradiente) | `to-indigo-500` |
| Destaque | `text-cyan-400` |
| Texto principal | `text-slate-100` |
| Texto secundário | `text-slate-400` |
| Entrada / sucesso | `text-emerald-400` |
| Saída / erro | `text-rose-400` |
| Alerta | `text-amber-400` |

### Gradientes padrão

- Fundo geral: `bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950`
- Botão primário e destaques: `bg-gradient-to-r from-violet-600 to-indigo-500`
- Título de destaque: `bg-gradient-to-r from-violet-400 to-cyan-400 bg-clip-text text-transparent`

## Tipografia

Fonte única: **Inter** (Google Fonts), com fallback `system-ui, sans-serif`.

| Uso | Classes |
|-----|---------|
| Título de página (h1) | `text-3xl font-bold text-slate-100` |
| Título de seção (h2) | `text-xl font-semibold text-slate-100` |
| Título de cartão (h3) | `text-lg font-medium text-slate-100` |
| Texto padrão | `text-base text-slate-300` |
| Texto auxiliar | `text-sm text-slate-400` |
| Valor monetário em destaque | `text-2xl font-bold` |

## Botões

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

## Formulários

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

As classes dos widgets são aplicadas via `attrs` nos formulários ou por um mixin único (`StyledFormMixin`), para que todos fiquem idênticos.

## Cartões e grids

```html
<!-- Cartão -->
<div class="rounded-2xl border border-slate-700 bg-slate-900/70 p-6 backdrop-blur">...</div>

<!-- Grid de cartões de resumo -->
<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">...</div>

<!-- Grid de conteúdo principal -->
<div class="grid grid-cols-1 gap-6 lg:grid-cols-3">
  <div class="lg:col-span-2">...</div>
  <div>...</div>
</div>
```

## Tabelas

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

## Navegação

- **Desktop:** barra superior fixa com logo à esquerda, links (Dashboard, Contas, Categorias, Transações, Perfil) e botão Sair à direita.
- **Mobile:** barra superior com botão de menu que abre um painel vertical, alternando a classe `hidden` com um pequeno trecho de JavaScript.
- Link ativo: `text-white border-b-2 border-violet-500`.
- Link inativo: `text-slate-400 hover:text-slate-200`.

```html
<nav class="sticky top-0 z-50 border-b border-slate-800 bg-slate-950/80 backdrop-blur">
  <div class="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
    <a href="/" class="bg-gradient-to-r from-violet-400 to-cyan-400 bg-clip-text text-xl font-bold text-transparent">Contiva</a>
    <!-- links desktop: hidden md:flex -->
    <!-- botão mobile: md:hidden -->
  </div>
</nav>
```

## Mensagens e badges

| Tipo | Classes |
|------|---------|
| Sucesso | `rounded-lg border border-emerald-500/30 bg-emerald-500/10 px-4 py-3 text-emerald-300` |
| Erro | `rounded-lg border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-rose-300` |
| Alerta | `rounded-lg border border-amber-500/30 bg-amber-500/10 px-4 py-3 text-amber-300` |
| Badge entrada | `rounded-full bg-emerald-500/10 px-2.5 py-0.5 text-xs font-medium text-emerald-400` |
| Badge saída | `rounded-full bg-rose-500/10 px-2.5 py-0.5 text-xs font-medium text-rose-400` |

## Layout base

```html
<body class="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 font-sans text-slate-300 antialiased">
  {% include 'components/navbar.html' %}
  <main class="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
    {% include 'components/messages.html' %}
    {% block content %}{% endblock %}
  </main>
</body>
```

## Componentes reutilizáveis

Devem ficar em `templates/components/`:

- `navbar.html`
- `messages.html`
- `form_field.html`
- `page_header.html`
- `empty_state.html`
- `pagination.html`
- `confirm_delete.html`

## Responsividade e acessibilidade

- Layout funcional de 320 px até telas grandes de desktop.
- Contraste adequado entre texto e fundo.
- `label` em todos os inputs.
- Foco visível em elementos interativos.
- TailwindCSS carregado via CDN no template base.
