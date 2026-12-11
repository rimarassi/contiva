# Agente de IA financeiro

> Funcionalidade planejada na **Sprint 8**. Este documento descreve o comportamento esperado, a arquitetura e a manutenção. Nada aqui existe em código até a sprint ser executada.
>
> Requisitos oficiais: [PRD, seção 9](../PRD.md#9-agente-de-ia-financeiro).

## O que é

Um agente de IA que lê os dados financeiros de **um usuário** e devolve uma análise em português brasileiro, com diagnóstico e dicas práticas. Ele não conversa com o usuário, não executa ações no banco e não acessa dados de terceiros: apenas consulta e resume o que já está cadastrado.

O resultado é salvo em `AIAnalysis`, formando um histórico. A análise concluída mais recente aparece no dashboard.

## Por que existe

Os números do Contiva mostram o que aconteceu, mas não o que significam. A análise com IA transforma saldos, categorias e transações em orientação útil, usando apenas o que o usuário já registrou. O escopo é deliberadamente pequeno: um texto por execução, não um assistente.

## Arquitetura

```text
ai/
├── agents/
│   └── finance_insight_agent.py   # ChatGroq + tools + system prompt + create_agent
├── management/commands/
│   └── run_finance_analysis.py    # ponto de entrada via CLI
├── services/
│   └── analysis_service.py        # orquestra agente e persistência
├── admin.py                       # AIAnalysis somente leitura
├── models.py                      # AIAnalysis
└── migrations/
```

O agente documental de referência fica fora da app, em [`agents/ai_integration_expert.md`](../agents/ai_integration_expert.md), junto dos demais agentes de desenvolvimento.

Três camadas, cada uma com uma responsabilidade:

| Camada | Arquivo | Responsabilidade |
|--------|---------|------------------|
| Apresentação/CLI | `run_finance_analysis.py` | Lê argumentos, escolhe usuários e imprime o resultado. |
| Orquestração | `analysis_service.py` | Cria o registro, define o período, chama o agente, grava sucesso ou falha. |
| Agente | `finance_insight_agent.py` | Monta o modelo, as tools e o prompt; devolve texto. |

O dashboard (`core/views.py` + `templates/core/dashboard.html`) apenas **lê** o resultado. Nenhuma view chama a Groq.

## Fluxo completo

```mermaid
flowchart TD
    A[python manage.py run_finance_analysis] --> B{--user informado?}
    B -->|Sim| C[Busca usuário por email]
    B -->|Não| D[Seleciona usuários ativos com transações]
    C --> E[analysis_service.generate_analysis_for_user]
    D --> E
    E --> F[Cria AIAnalysis status=pending]
    F --> G[finance_insight_agent.run_finance_agent]
    G --> H[ChatGroq openai/gpt-oss-120b]
    H -->|tool call| I[Tools filtradas por user]
    I --> J[(SQLite)]
    J --> I
    I --> H
    H --> K[Texto da análise em pt-BR]
    K --> L[Salva content e status=completed]
    F -.->|exceção| M[status=failed + error_message + log]
    L --> N[DashboardView busca última completed]
    M --> N
    N --> O[Cartão Análise com IA ou estado vazio]
```

1. O command recebe um email ou percorre todos os usuários elegíveis.
2. O serviço cria um `AIAnalysis` `pending` e define o período (mês corrente por padrão).
3. O agente recebe o prompt com o período e as tools; o modelo decide o que consultar.
4. As tools executam queries no ORM **já filtradas pelo usuário da análise**.
5. O texto final volta, é salvo em `content` e o status vira `completed`.
6. O dashboard exibe a análise concluída mais recente. Falhas não aparecem e não quebram a tela.

## Modelo de dados

`AIAnalysis` (`ai/models.py`):

| Campo | Tipo | Observação |
|-------|------|------------|
| `user` | FK `AUTH_USER_MODEL` | `CASCADE`, `related_name='ai_analyses'`. |
| `status` | `CharField` + `TextChoices` | `pending`, `completed`, `failed`. |
| `period_start` / `period_end` | `DateField` | Período coberto pela análise. |
| `content` | `TextField` | Texto gerado; vazio enquanto pendente. |
| `model_name` | `CharField` | Registra o modelo usado, padrão `openai/gpt-oss-120b`. |
| `error_message` | `TextField` | Só preenchido em `failed`. |
| `created_at` / `updated_at` | `DateTimeField` | Auditoria padrão do projeto. |

Regras:

- Cada execução cria um registro novo; nada é sobrescrito.
- `Meta.ordering = ['-created_at']` e `get_latest_by = 'created_at'`.
- A última análise exibida é `user.ai_analyses.filter(status='completed').first()`.
- O admin é somente leitura, para consulta e auditoria.

## Tecnologias

| Item | Valor |
|------|-------|
| Framework de agente | LangChain 1.x (`langchain==1.5.3`, `create_agent`) |
| Integração | `langchain-groq==1.2.1` (`ChatGroq`) |
| Provedor/modelo | Groq · `openai/gpt-oss-120b` |
| Temperatura | `0` |
| Chave | `GROQ_API_KEY` no `.env` (nunca versionado) |
| Configuração do modelo | `AI_MODEL_NAME` no `.env`, padrão `openai/gpt-oss-120b` |

`requirements.txt` já inclui `langchain==1.5.3` e `langchain-groq==1.2.1`. Nenhuma dependência além dessas é necessária.

## Configuração

`core/settings.py` carrega o `.env` com `load_dotenv(BASE_DIR / '.env')` — infraestrutura criada na Sprint 1 — e expõe:

```python
GROQ_API_KEY = os.environ.get('GROQ_API_KEY', '')
AI_MODEL_NAME = os.environ.get('AI_MODEL_NAME', 'openai/gpt-oss-120b')
```

Preencha no `.env`, na raiz do projeto:

```text
GROQ_API_KEY=sua-chave
AI_MODEL_NAME=openai/gpt-oss-120b
```

O `.env` é ignorado pelo git; o `.env.example` é o modelo versionado. Para sobrescrever sem editar o arquivo, use uma variável de sessão do PowerShell:

```powershell
$env:GROQ_API_KEY = 'sua-chave'
```

A chave nunca é versionada. Sem ela, o command falha com mensagem clara e **não** cria análise.

## Como executar

```powershell
.\venv\Scripts\Activate.ps1

# Todos os usuários ativos com pelo menos uma transação
python manage.py run_finance_analysis

# Um usuário específico
python manage.py run_finance_analysis --user admin@contiva.com
```

Saída esperada:

```text
Usuários analisados: 2
Concluídas: 2
Falhas: 0
- admin@contiva.com: análise #12 concluída
- maria@exemplo.com: análise #13 concluída
```

O comando é síncrono e manual. Não existe endpoint HTTP, botão na interface nem agendamento nesta etapa.

## Como aparece no dashboard

`DashboardView` adiciona `latest_ai_analysis` ao contexto e o template renderiza um cartão com:

- título **Análise com IA**;
- o texto da análise (com quebras de linha preservadas);
- o período analisado e a data de geração;
- estado vazio explicando que a análise aparece ali quando for gerada.

O cartão é independente dos demais dados: dashboard parcial ou análise ausente não geram erro.

## Segurança e privacidade

- **Isolamento por usuário:** as tools são criadas em uma factory que captura o `user` por closure. O modelo não recebe nem informa o usuário; só escolhe a consulta e o período.
- **Somente leitura:** nenhuma tool cria, altera ou exclui registros.
- **Dados enviados:** agregados, nomes de contas e categorias e descrições de transações recentes. Nada além do que o usuário cadastrou.
- **Limites:** uma chamada por usuário por execução, período restrito ao mês corrente e limite nas transações recentes, para controlar custo e tokens.
- **Alucinação:** o system prompt proíbe inventar valores e recomendar investimentos específicos; o texto é apresentado como sugestão.

## Falhas e diagnóstico

| Sintoma | Causa provável | O que fazer |
|---------|----------------|-------------|
| `GROQ_API_KEY não configurada` | Variável ausente na sessão | Definir a variável e rodar de novo. |
| Análise com `status=failed` | Erro de rede, limite de uso ou resposta inválida | Ler `error_message` e o log do console; rodar novamente. |
| Cartão vazio no dashboard | Nenhuma análise `completed` | Verificar se o command rodou e se o usuário possui transações. |
| Texto genérico, sem números | Tools não foram chamadas | Revisar o system prompt e as docstrings das tools. |

O serviço captura exceções, registra a falha e continua para os próximos usuários; o command não aborta a fila inteira.

## Manutenção e expansão

### Ajustar o tom ou as regras

Edite apenas o system prompt em `finance_insight_agent.py`. Ele concentra papel, limites e formato da resposta. Mantenha a exigência de usar as tools e de responder em português com valores em reais.

### Adicionar uma tool

1. Escreva a função dentro da factory `build_finance_tools(user)`.
2. Decore com `@tool` e documente em português quando ela deve ser usada.
3. Filtre sempre por `user`; nunca aceite usuário, conta ou categoria de outro dono como parâmetro.
4. Retorne texto curto e formatado em reais.
5. Inclua a tool na lista passada para `create_agent`.

### Trocar de modelo ou provedor

Altere `AI_MODEL_NAME` (ou o provedor em `finance_insight_agent.py`). O restante da arquitetura não muda, porque o serviço só conhece texto de entrada e saída.

### Expandir o período

O serviço já aceita `period_start` e `period_end`. Para análises mensais comparativas, adicione um argumento ao command e monte o texto no serviço, sem tocar nas tools.

### Quando criar a interface

Quando houver demanda, a evolução natural é:

1. uma view com `LoginRequiredMixin` que dispara a análise do usuário logado (fila ou chamada síncrona);
2. uma página de histórico lendo `user.ai_analyses`;
3. agendamento periódico, se o custo por usuário justificar.

Nada disso pertence à Sprint 8.

## Referências

- [PRD, seção 9](../PRD.md#9-agente-de-ia-financeiro)
- [Estrutura e arquitetura](estrutura-e-arquitetura.md)
- [Padrões de dados](padroes-de-dados.md)
- [Agente de referência para novas integrações](../agents/ai_integration_expert.md)
