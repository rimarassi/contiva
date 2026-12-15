# Design system

> Requisito oficial na [seção 5 do PRD](../PRD.md). Este documento explica como o sistema está implementado e como aplicar cada peça no dia a dia.

Tudo vive em `templates/base.html`: os tokens ficam em `@theme` e as classes de componente em `@layer components`. Templates de app não definem cores, raios ou tamanhos de fonte próprios — apenas compõem as classes descritas aqui.

## Princípios

1. **O dado é o protagonista.** O valor monetário é o elemento de maior peso da tela. Títulos, rótulos e metadados são discretos.
2. **Uma cor de ação.** O azul aparece em ação primária, link ativo e foco. Verde e vermelho existem só para entrada e saída de dinheiro.
3. **Contido, não ornamentado.** Sem gradiente, transparência, desfoque, sombra ou emoji. Hierarquia por tipografia, espaço e borda.
4. **Denso e legível.** Espaçamento compacto para ver o extrato inteiro, com ritmo previsível.

## Tokens

Declarados em `@theme` e usados como utilitários (`bg-surface`, `text-ink-2`, `border-line`).

| Token | Hex | Uso |
|-------|-----|-----|
| `canvas` | `#0C0E0D` | Fundo da página |
| `surface` | `#121513` | Cartões, tabelas, alertas |
| `raised` | `#171B18` | Campos, cabeçalho de tabela, hover |
| `line` | `#232823` | Bordas e divisórias |
| `line-strong` | `#333A34` | Borda de botão secundário e checkbox |
| `ink` | `#E6E9E4` | Texto principal e valores |
| `ink-2` | `#9BA49C` | Texto secundário e células |
| `ink-3` | `#7C857D` | Apoio, cabeçalho de tabela, placeholder |
| `accent` | `#3B5BDB` | Ação primária, página atual |
| `accent-hover` | `#3350C0` | Hover da ação primária |
| `accent-soft` | `#8FA6F0` | Foco, link ativo, borda de campo em foco |
| `income` | `#4CC38A` | Entradas |
| `expense` | `#F0736A` | Saídas, erro de campo, exclusão textual |
| `danger` | `#B23A36` | Fundo da confirmação de exclusão |
| `danger-hover` | `#98302D` | Hover da confirmação |
| `warning` | `#D9A441` | Inativo e avisos |

Raios: `--radius-control` = 6 px (botão, campo, badge, paginação) e `--radius-card` = 10 px (cartão, tabela). Não use outros valores.

Contraste verificado: `ink`/`canvas` 15,8:1; `ink-2`/`surface` 7,2:1; `ink-3`/`surface` 4,8:1; branco/`accent` 5,7:1; `income`/`surface` 8,3:1; `expense`/`surface` 6,5:1.

## Tipografia

**IBM Plex Sans**, pesos 400, 500 e 600, carregada do Google Fonts. Não existe peso 700 na interface.

| Papel | Classe | Valor |
|-------|--------|-------|
| Título da página | `.page-title` | 22 px / 600 / `ink` |
| Título de seção | `.section-title` | 15 px / 600 / `ink` |
| Rótulo de seção | `.eyebrow` | 11 px / 600 / maiúsculas / `ink-3` |
| Corpo | `text-sm` (14 px) | 400 / `ink-2` |
| Apoio | `text-[0.8125rem]` (13 px) | `ink-2` ou `ink-3` |
| Cabeçalho de tabela | `.ledger th` | 11 px / 600 / maiúsculas / `ink-3` |
| Valor | `.num` | `tabular-nums`, alinhado à direita |

## Espaçamento e layout

- Contêiner principal: `mx-auto w-full max-w-6xl px-4 sm:px-6 lg:px-8`, `pt-6 pb-12`.
- Escala de espaço em múltiplos de 4 px; blocos de topo separados por 20–24 px.
- Preenchimento de cartão: `p-4 sm:p-5`; cabeçalho de cartão `px-4 py-3 sm:px-5`.
- Nenhuma sombra. Profundidade vem de `canvas` → `surface` → `raised` e de bordas de 1 px.

## Classes de componente

Todas em `@layer components` no `base.html`.

| Classe | Para que serve |
|--------|----------------|
| `.btn` + `.btn-primary` / `.btn-secondary` / `.btn-ghost` / `.btn-danger` / `.btn-danger-solid` | Botões; `.btn-sm` (32 px) e `.btn-lg` (40 px) ajustam a altura |
| `.field-label` | Rótulo de campo, sempre visível, 13 px/500 `ink-2` |
| `.field-input` | `input` padrão: 36 px, `raised`, borda `line`, foco `accent-soft` |
| `.field-select` / `.field-textarea` / `.field-checkbox` / `.field-file` | Variantes de widget |
| `.field-invalid` | No contêiner do campo; pinta a borda de `expense`, inclusive em foco |
| `.card` / `.card-header` / `.card-body` | Superfície base, cabeçalho com borda inferior e corpo com preenchimento |
| `.ledger` | Tabela: cabeçalho `raised`, células 13 px, divisórias `line`, hover `raised/60` |
| `.num` | Números tabulares para valores monetários |
| `.badge` + `.badge-income` / `.badge-expense` / `.badge-neutral` / `.badge-warning` | Rótulos de tipo e status |
| `.alert` + `.alert-success` / `.alert-error` / `.alert-warning` / `.alert-info` | Mensagens com barra de 3 px à esquerda |
| `.page-link` / `.page-link-active` / `.page-link-disabled` | Paginação |
| `.action-link` / `.action-link-danger` | Ações dentro de linhas de tabela |
| `.nav-link` / `.nav-link-active` / `.nav-link-mobile` / `.nav-link-mobile-active` | Navegação |
| `.filter-chip` | Indicador de filtro aplicado |
| `.eyebrow` / `.page-title` / `.section-title` | Tipografia de títulos |

### Exemplo de botão

```html
{% include 'components/button.html' with label='Nova conta' href=url variant='primary' %}
{% include 'components/button.html' with label='Cancelar' href=url variant='secondary' %}
```

O include aceita `href` (gera `<a>`) ou nenhum (gera `<button type="submit">`), além de `variant`, `size` e `aria_label`.

## Componentes de template (`templates/components/`)

| Componente | Parâmetros |
|------------|------------|
| `navbar.html` | — (usa `request.path` para o link ativo) |
| `messages.html` | — (consome `messages`) |
| `page_header.html` | `title`, `subtitle`, `action_url`, `action_label` |
| `form_field.html` | `field` (BoundField) |
| `form_errors.html` | `errors` (erros não associados a campo) |
| `form_actions.html` | `submit_label`, `cancel_url`, `cancel_label` |
| `button.html` | `label`, `href`, `variant`, `size`, `aria_label` |
| `badge.html` | `label`, `tone` (`income`, `expense`, `neutral`, `warning`) |
| `amount.html` | `value`, `kind` (`income`, `expense`, `muted`, vazio = neutro), `signed` |
| `empty_state.html` | `title`, `description`, `action_url`, `action_label` |
| `pagination.html` | — (usa `page_obj`) |
| `confirm_delete.html` | `title`, `message`, `object`, `cancel_url`, `confirm_label` |

## Padrões de tela

### Página de listagem

```html
{% include 'components/page_header.html' with title='Contas' subtitle='...' action_url=create_url action_label='Nova conta' %}

<div class="card overflow-hidden">
  <div class="overflow-x-auto">
    <table class="ledger">...</table>
  </div>
</div>
```

Abaixo de `lg`, a tabela é substituída por uma lista de itens (`.lg:hidden` / `.hidden lg:block`). Nunca use grade de cartões para listar registros.

### Formulário

```html
<form method="post" class="card card-body space-y-4">
  {% csrf_token %}
  {% include 'components/form_errors.html' with errors=form.non_field_errors %}
  {% include 'components/form_field.html' with field=form.name %}
  {% include 'components/form_actions.html' with submit_label='Salvar' cancel_url=cancel_url %}
</form>
```

`form_actions.html` já traz a borda superior, o alinhamento à direita no desktop e o empilhamento em largura total no mobile.

### Dashboard

- Faixa de resumo única: `grid grid-cols-1 divide-y divide-line sm:grid-cols-3 sm:divide-x sm:divide-y-0` dentro de um `.card`.
- Conteúdo: `grid gap-4 lg:grid-cols-3`, transações em `lg:col-span-2` e contas na coluna restante.
- O saldo total é o maior número da tela; entradas e saídas ficam menores, na cor do tipo.

### Autenticação

Cartão `max-w-sm` centralizado (`py-8 sm:py-14`), título de 20 px, campos empilhados e botão primário de largura total. O link de alternância (Entrar / Cadastre-se) fica em uma faixa com borda superior.

### Página pública

Hero assimétrico (texto à esquerda, prévia do extrato à direita), seguido de seções que mostram comportamento concreto: como o extrato é lido, a fórmula do saldo (`saldo inicial + entradas − saídas`) e o que o dashboard exibe. **Entrar** e **Cadastre-se** aparecem na navbar e no hero, visíveis inclusive em 320 px. A chamada final repete apenas **Cadastre-se** e o rodapé não tem links de acesso, para não multiplicar CTAs ao longo da rolagem. Evite frases genéricas de marketing.

## Valores monetários

- Sempre use `components/amount.html` em telas do app; ele aplica `.num` e a cor conforme `kind`.
- `kind='income'` adiciona `+`, `kind='expense'` adiciona `−` quando `signed=True`.
- Saldos são neutros (`ink`) mesmo quando positivos; saldo negativo usa `expense`.
- Em tabelas, a coluna de valor é alinhada à direita (`text-right`).

## Responsividade e acessibilidade

- Layout funcional de 320 px a telas grandes, sem rolagem horizontal em nenhuma largura.
- `label` visível em todos os campos; placeholder nunca substitui rótulo.
- Foco: regra global em `:where(a, button, input, select, textarea, summary):focus-visible` com `outline: 2px solid var(--color-accent-soft)` e `outline-offset: 2px`. Não use `focus:outline-none`.
- Transições limitam-se a cor, fundo e borda; `outline-color` nunca transiciona.
- Estado atual da navegação é indicado por `aria-current="page"`; a paginação usa `aria-label="Paginação"`.
- Mensagens usam `role="alert"`; o botão do menu mobile usa `aria-expanded` e `aria-controls`.

## Proibições

Não introduza no interior do app:

- `bg-gradient-*`, `backdrop-blur`, `shadow-*`, `rounded-full`, `rounded-2xl` ou `opacity` sobre superfícies;
- segunda cor de acento, ou verde/vermelho fora do contexto de dinheiro;
- emoji, ícones decorativos ou ilustrações;
- classes de estilo escritas direto no template quando já existe classe de componente.

## Checklist antes de concluir uma tela

- [ ] Usa `.page-title` no `h1` e `page_header.html` quando houver subtítulo ou ação.
- [ ] Apenas um `.btn-primary` na tela.
- [ ] Valores monetários via `amount.html`, alinhados à direita em tabelas.
- [ ] Tabela com alternativa em lista abaixo de `lg` e sem rolagem horizontal.
- [ ] Campos com `form_field.html` e `.field-input` vindo do `StyledFormMixin`.
- [ ] Nenhuma cor, raio ou sombra fora dos tokens.
- [ ] `python manage.py check` e `python manage.py test` sem erros.
