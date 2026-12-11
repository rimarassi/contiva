"""Agente LangChain que analisa os dados financeiros de um usuário."""

from datetime import date
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db.models import Q, Sum

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq

from accounts.models import Account
from transactions.models import Transaction, TransactionType


FINANCE_AGENT_PROMPT = """Você é um analista financeiro pessoal do Contiva, \
conversando com um usuário não técnico.

Regras obrigatórias:
- Use SEMPRE as ferramentas disponíveis para consultar os dados antes de responder.
- Nunca invente valores, contas, categorias ou transações. Se uma ferramenta \
indicar que não há dados, diga o que falta em vez de supor.
- Use apenas os dados retornados pelas ferramentas da execução atual.
- Não recomende investimentos específicos nem cite produtos financeiros \
(CDB, Tesouro Direto, fundos, ações, criptomoedas). Limite-se a orientar sobre \
reserva de emergência, controle de gastos e organização do orçamento.
- Não prometa retornos e não faça julgamentos sobre os gastos do usuário.
- Responda em português brasileiro, com valores em reais (R$).
- Responda em texto simples, sem Markdown: não use asteriscos, títulos com \
#, linhas de separação, tabelas ou blocos de código.

Formato da resposta, em parágrafos separados:
Primeiro, um diagnóstico curto da situação financeira no período analisado.
Depois, de 2 a 4 dicas práticas e realistas, citando valores em reais quando \
existirem.
"""


def format_currency(value):
    formatted = f'{Decimal(value):,.2f}'
    formatted = formatted.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'R$ {formatted}'


def _parse_period(period_start, period_end):
    try:
        start = date.fromisoformat(period_start)
        end = date.fromisoformat(period_end)
    except (TypeError, ValueError):
        return None, None
    return start, end


def ensure_agent_configured():
    if not settings.GROQ_API_KEY.strip():
        raise ImproperlyConfigured(
            'GROQ_API_KEY não configurada. Defina a variável no .env antes '
            'de gerar a análise.'
        )


def build_finance_tools(user):
    """Cria as tools de consulta já filtradas pelo usuário da análise."""

    @tool
    def get_account_balances() -> str:
        """Lista as contas do usuário com o saldo atual de cada uma.

        Use antes de qualquer diagnóstico para conhecer o patrimônio
        disponível nas contas.
        """
        accounts = list(Account.objects.filter(user=user))
        if not accounts:
            return 'O usuário não possui contas cadastradas.'

        lines = [
            f'{account.name} ({account.get_account_type_display()}): '
            f'{format_currency(account.current_balance)}'
            for account in accounts
        ]
        total = sum(
            (account.current_balance for account in accounts),
            Decimal('0.00'),
        )
        lines.append(f'Saldo total: {format_currency(total)}')
        return '\n'.join(lines)

    @tool
    def get_period_summary(period_start: str, period_end: str) -> str:
        """Resume as entradas, as saídas e o resultado de um período.

        Use para entender o fluxo de caixa. Informe as datas no formato
        AAAA-MM-DD, com o período inclusivo.
        """
        start, end = _parse_period(period_start, period_end)
        if start is None or end is None:
            return 'Datas inválidas. Use o formato AAAA-MM-DD.'

        totals = Transaction.objects.filter(
            user=user,
            date__gte=start,
            date__lte=end,
        ).aggregate(
            income=Sum(
                'amount',
                filter=Q(transaction_type=TransactionType.INCOME),
            ),
            expense=Sum(
                'amount',
                filter=Q(transaction_type=TransactionType.EXPENSE),
            ),
        )
        income = totals['income'] or Decimal('0.00')
        expense = totals['expense'] or Decimal('0.00')
        return (
            f'Período de {start:%d/%m/%Y} a {end:%d/%m/%Y}:\n'
            f'Entradas: {format_currency(income)}\n'
            f'Saídas: {format_currency(expense)}\n'
            f'Resultado: {format_currency(income - expense)}'
        )

    @tool
    def get_expenses_by_category(period_start: str, period_end: str) -> str:
        """Lista as saídas do período agrupadas por categoria, da maior
        para a menor.

        Use para identificar onde o usuário mais gasta. Informe as datas
        no formato AAAA-MM-DD, com o período inclusivo.
        """
        start, end = _parse_period(period_start, period_end)
        if start is None or end is None:
            return 'Datas inválidas. Use o formato AAAA-MM-DD.'

        expenses = (
            Transaction.objects.filter(
                user=user,
                transaction_type=TransactionType.EXPENSE,
                date__gte=start,
                date__lte=end,
            )
            .values('category__name')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )
        if not expenses:
            return 'Não há saídas registradas no período informado.'

        return '\n'.join(
            f'{name}: {format_currency(total)}'
            for name, total in expenses.values_list('category__name', 'total')
        )

    @tool
    def get_recent_transactions(limit: int = 10) -> str:
        """Lista as transações mais recentes do usuário.

        Use para citar exemplos concretos de movimentações. O limite padrão
        é 10 e o máximo é 50.
        """
        limit = max(1, min(int(limit), 50))
        transactions = Transaction.objects.filter(user=user).select_related(
            'account',
            'category',
        )[:limit]
        if not transactions:
            return 'O usuário não possui transações registradas.'

        return '\n'.join(
            f'{transaction.date:%d/%m/%Y} - {transaction.description} - '
            f'{transaction.category.name} - {transaction.account.name} - '
            f'{transaction.get_transaction_type_display()}: '
            f'{format_currency(transaction.amount)}'
            for transaction in transactions
        )

    return [
        get_account_balances,
        get_period_summary,
        get_expenses_by_category,
        get_recent_transactions,
    ]


def run_finance_agent(user, period_start, period_end):
    """Executa o agente e devolve o texto da análise."""
    ensure_agent_configured()

    model = ChatGroq(
        model=settings.AI_MODEL_NAME,
        api_key=settings.GROQ_API_KEY,
        temperature=0,
        timeout=60,
        max_retries=2,
    )
    agent = create_agent(
        model,
        tools=build_finance_tools(user),
        system_prompt=FINANCE_AGENT_PROMPT,
    )

    user_message = (
        f'Gere a análise financeira do período de '
        f'{period_start:%d/%m/%Y} a {period_end:%d/%m/%Y}.'
    )
    result = agent.invoke({
        'messages': [{'role': 'user', 'content': user_message}],
    })
    content = result['messages'][-1].content
    if isinstance(content, list):
        content = ''.join(
            block if isinstance(block, str) else block.get('text', '')
            for block in content
        )
    return content.strip()
