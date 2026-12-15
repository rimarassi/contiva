from datetime import date
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from accounts.models import Account, AccountType
from ai.agents.finance_insight_agent import (
    build_finance_tools,
    ensure_agent_configured,
    format_currency,
)
from ai.models import AIAnalysis, AnalysisStatus
from ai.services.analysis_service import (
    generate_analyses_for_all_users,
    generate_analysis_for_user,
)
from categories.models import Category, CategoryType
from transactions.models import Transaction, TransactionType
from users.models import User

AGENT_SETTINGS = {
    'GROQ_API_KEY': 'chave-de-teste',
    'AI_MODEL_NAME': 'modelo-de-teste',
}


def create_user(email='agente@example.com', is_active=True):
    return User.objects.create_user(
        email=email,
        password='senha-forte-123',
        is_active=is_active,
    )


def create_account(user, name='Conta corrente', initial_balance='1000.00'):
    return Account.objects.create(
        user=user,
        name=name,
        account_type=AccountType.CHECKING,
        initial_balance=Decimal(initial_balance),
    )


def create_category(user, name, category_type):
    return Category.objects.create(
        user=user,
        name=name,
        category_type=category_type,
    )


def create_transaction(
    user,
    account,
    category,
    amount,
    transaction_type,
    transaction_date=None,
    description='Transação de teste',
):
    return Transaction.objects.create(
        user=user,
        account=account,
        category=category,
        transaction_type=transaction_type,
        amount=Decimal(amount),
        date=transaction_date or timezone.localdate(),
        description=description,
    )


def get_tools(user):
    return {tool.name: tool for tool in build_finance_tools(user)}


class FormatCurrencyTests(TestCase):
    def test_formats_decimal_with_brazilian_separators(self):
        self.assertEqual(format_currency(Decimal('1234.5')), 'R$ 1.234,50')

    def test_formats_zero(self):
        self.assertEqual(format_currency(Decimal('0.00')), 'R$ 0,00')


class AgentConfigurationTests(TestCase):
    @override_settings(GROQ_API_KEY='')
    def test_missing_api_key_raises_improperly_configured(self):
        with self.assertRaises(ImproperlyConfigured):
            ensure_agent_configured()

    @override_settings(**AGENT_SETTINGS)
    def test_configured_api_key_does_not_raise(self):
        ensure_agent_configured()


@override_settings(**AGENT_SETTINGS)
class FinanceToolsTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.other_user = create_user(email='outro@example.com')
        self.account = create_account(self.user)
        self.income_category = create_category(
            self.user, 'Salário', CategoryType.INCOME
        )
        self.expense_category = create_category(
            self.user, 'Mercado', CategoryType.EXPENSE
        )
        self.tools = get_tools(self.user)

    def test_all_expected_tools_are_registered(self):
        self.assertEqual(
            set(self.tools),
            {
                'get_account_balances',
                'get_period_summary',
                'get_expenses_by_category',
                'get_recent_transactions',
            },
        )

    def test_account_balances_include_only_own_accounts(self):
        create_account(self.other_user, name='Conta alheia')

        result = self.tools['get_account_balances'].invoke({})

        self.assertIn('Conta corrente', result)
        self.assertNotIn('Conta alheia', result)
        self.assertIn('R$ 1.000,00', result)
        self.assertIn('Saldo total: R$ 1.000,00', result)

    def test_account_balances_without_accounts(self):
        tools = get_tools(self.other_user)

        result = tools['get_account_balances'].invoke({})

        self.assertIn('não possui contas', result)

    def test_period_summary_sums_income_and_expense(self):
        create_transaction(
            self.user,
            self.account,
            self.income_category,
            '2500.00',
            TransactionType.INCOME,
            transaction_date=date(2026, 1, 10),
        )
        create_transaction(
            self.user,
            self.account,
            self.expense_category,
            '400.50',
            TransactionType.EXPENSE,
            transaction_date=date(2026, 1, 20),
        )
        create_transaction(
            self.other_user,
            create_account(self.other_user),
            create_category(
                self.other_user, 'Alheia', CategoryType.INCOME
            ),
            '9999.00',
            TransactionType.INCOME,
            transaction_date=date(2026, 1, 15),
        )

        result = self.tools['get_period_summary'].invoke({
            'period_start': '2026-01-01',
            'period_end': '2026-01-31',
        })

        self.assertIn('Entradas: R$ 2.500,00', result)
        self.assertIn('Saídas: R$ 400,50', result)
        self.assertIn('Resultado: R$ 2.099,50', result)

    def test_period_summary_ignores_transactions_outside_period(self):
        create_transaction(
            self.user,
            self.account,
            self.income_category,
            '100.00',
            TransactionType.INCOME,
            transaction_date=date(2025, 12, 31),
        )

        result = self.tools['get_period_summary'].invoke({
            'period_start': '2026-01-01',
            'period_end': '2026-01-31',
        })

        self.assertIn('Entradas: R$ 0,00', result)

    def test_period_summary_rejects_invalid_dates(self):
        result = self.tools['get_period_summary'].invoke({
            'period_start': '01/01/2026',
            'period_end': '31/01/2026',
        })

        self.assertIn('Datas inválidas', result)

    def test_expenses_by_category_are_grouped_and_ordered(self):
        create_transaction(
            self.user,
            self.account,
            self.expense_category,
            '300.00',
            TransactionType.EXPENSE,
            transaction_date=date(2026, 1, 5),
        )
        create_transaction(
            self.user,
            self.account,
            self.expense_category,
            '200.00',
            TransactionType.EXPENSE,
            transaction_date=date(2026, 1, 6),
        )
        other_category = create_category(
            self.user, 'Transporte', CategoryType.EXPENSE
        )
        create_transaction(
            self.user,
            self.account,
            other_category,
            '100.00',
            TransactionType.EXPENSE,
            transaction_date=date(2026, 1, 7),
        )

        result = self.tools['get_expenses_by_category'].invoke({
            'period_start': '2026-01-01',
            'period_end': '2026-01-31',
        })

        lines = result.splitlines()
        self.assertEqual(lines[0], 'Mercado: R$ 500,00')
        self.assertEqual(lines[1], 'Transporte: R$ 100,00')

    def test_expenses_by_category_without_expenses(self):
        result = self.tools['get_expenses_by_category'].invoke({
            'period_start': '2026-01-01',
            'period_end': '2026-01-31',
        })

        self.assertIn('Não há saídas', result)

    def test_recent_transactions_are_limited(self):
        for index in range(3):
            create_transaction(
                self.user,
                self.account,
                self.income_category,
                '10.00',
                TransactionType.INCOME,
                description=f'Lançamento {index}',
            )

        result = self.tools['get_recent_transactions'].invoke({'limit': 2})

        self.assertEqual(len(result.splitlines()), 2)

    def test_recent_transactions_include_only_own_data(self):
        create_transaction(
            self.other_user,
            create_account(self.other_user),
            create_category(
                self.other_user, 'Alheia', CategoryType.INCOME
            ),
            '50.00',
            TransactionType.INCOME,
            description='Transação alheia',
        )

        result = self.tools['get_recent_transactions'].invoke({})

        self.assertNotIn('Transação alheia', result)
        self.assertIn('não possui transações', result)


@override_settings(**AGENT_SETTINGS)
class AnalysisServiceTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.account = create_account(self.user)
        self.income_category = create_category(
            self.user, 'Salário', CategoryType.INCOME
        )

    @override_settings(GROQ_API_KEY='')
    def test_missing_api_key_does_not_create_analysis(self):
        with self.assertRaises(ImproperlyConfigured):
            generate_analysis_for_user(self.user)

        self.assertFalse(AIAnalysis.objects.exists())

    @patch(
        'ai.services.analysis_service.run_finance_agent',
        return_value='Diagnóstico da situação financeira.',
    )
    def test_successful_analysis_is_completed(self, run_agent):
        analysis = generate_analysis_for_user(self.user)

        self.assertEqual(analysis.status, AnalysisStatus.COMPLETED)
        self.assertEqual(
            analysis.content, 'Diagnóstico da situação financeira.'
        )
        self.assertEqual(analysis.model_name, 'modelo-de-teste')
        self.assertEqual(analysis.error_message, '')
        run_agent.assert_called_once()

    @patch(
        'ai.services.analysis_service.run_finance_agent',
        return_value='Conteúdo gerado.',
    )
    def test_default_period_is_the_current_month(self, run_agent):
        analysis = generate_analysis_for_user(self.user)

        today = timezone.localdate()
        self.assertEqual(analysis.period_start, today.replace(day=1))
        self.assertEqual(analysis.period_end.month, today.month)
        self.assertEqual(analysis.period_end.year, today.year)

    @patch(
        'ai.services.analysis_service.run_finance_agent',
        return_value='Conteúdo gerado.',
    )
    def test_explicit_period_is_persisted(self, run_agent):
        analysis = generate_analysis_for_user(
            self.user,
            period_start=date(2026, 1, 1),
            period_end=date(2026, 1, 31),
        )

        self.assertEqual(analysis.period_start, date(2026, 1, 1))
        self.assertEqual(analysis.period_end, date(2026, 1, 31))

    @patch('ai.services.analysis_service.run_finance_agent', return_value='')
    def test_empty_content_marks_analysis_as_failed(self, run_agent):
        analysis = generate_analysis_for_user(self.user)

        self.assertEqual(analysis.status, AnalysisStatus.FAILED)
        self.assertIn('não retornou conteúdo', analysis.error_message)
        self.assertEqual(analysis.content, '')

    @patch(
        'ai.services.analysis_service.run_finance_agent',
        side_effect=RuntimeError('Falha na API'),
    )
    def test_agent_error_marks_analysis_as_failed(self, run_agent):
        analysis = generate_analysis_for_user(self.user)

        self.assertEqual(analysis.status, AnalysisStatus.FAILED)
        self.assertEqual(analysis.error_message, 'Falha na API')
        self.assertTrue(
            AIAnalysis.objects.filter(pk=analysis.pk).exists()
        )

    @patch(
        'ai.services.analysis_service.run_finance_agent',
        return_value='Conteúdo gerado.',
    )
    def test_all_users_only_includes_active_users_with_transactions(
        self, run_agent
    ):
        create_transaction(
            self.user,
            self.account,
            self.income_category,
            '100.00',
            TransactionType.INCOME,
        )
        inactive_user = create_user(
            email='inativo@example.com', is_active=False
        )
        create_transaction(
            inactive_user,
            create_account(inactive_user),
            create_category(
                inactive_user, 'Salário', CategoryType.INCOME
            ),
            '100.00',
            TransactionType.INCOME,
        )
        create_user(email='sem-dados@example.com')

        analyses = generate_analyses_for_all_users()

        self.assertEqual(len(analyses), 1)
        self.assertEqual(analyses[0].user, self.user)


@override_settings(**AGENT_SETTINGS)
class RunFinanceAnalysisCommandTests(TestCase):
    def setUp(self):
        self.user = create_user()

    @override_settings(GROQ_API_KEY='')
    def test_missing_api_key_raises_command_error(self):
        with self.assertRaises(CommandError):
            call_command('run_finance_analysis')

        self.assertFalse(AIAnalysis.objects.exists())

    def test_unknown_email_raises_command_error(self):
        with self.assertRaises(CommandError):
            call_command(
                'run_finance_analysis', '--user', 'ninguem@example.com'
            )

    @patch(
        'ai.management.commands.run_finance_analysis'
        '.generate_analysis_for_user'
    )
    def test_command_reports_completed_analysis(self, generate):
        analysis = AIAnalysis.objects.create(
            user=self.user,
            status=AnalysisStatus.COMPLETED,
            period_start=date(2026, 1, 1),
            period_end=date(2026, 1, 31),
            content='Análise pronta.',
        )
        generate.return_value = analysis
        stdout = StringIO()

        call_command(
            'run_finance_analysis',
            '--user',
            self.user.email,
            stdout=stdout,
        )

        output = stdout.getvalue()
        self.assertIn('Usuários analisados: 1', output)
        self.assertIn('Concluídas: 1', output)
        self.assertIn(self.user.email, output)

    @patch(
        'ai.management.commands.run_finance_analysis'
        '.generate_analyses_for_all_users'
    )
    def test_command_reports_failed_analysis(self, generate):
        analysis = AIAnalysis.objects.create(
            user=self.user,
            status=AnalysisStatus.FAILED,
            period_start=date(2026, 1, 1),
            period_end=date(2026, 1, 31),
            error_message='Falha na API',
        )
        generate.return_value = [analysis]
        stdout = StringIO()

        call_command('run_finance_analysis', stdout=stdout)

        self.assertIn('Falhas: 1', stdout.getvalue())


class DashboardAnalysisTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.url = reverse('dashboard')

    def create_analysis(self, status, content='', user=None):
        return AIAnalysis.objects.create(
            user=user or self.user,
            status=status,
            period_start=date(2026, 1, 1),
            period_end=date(2026, 1, 31),
            content=content,
        )

    def test_dashboard_shows_latest_completed_analysis(self):
        self.create_analysis(AnalysisStatus.COMPLETED, 'Análise antiga.')
        self.create_analysis(AnalysisStatus.COMPLETED, 'Análise mais nova.')

        response = self.client.get(self.url)

        self.assertContains(response, 'Análise mais nova.')
        self.assertNotContains(response, 'Análise antiga.')

    def test_dashboard_ignores_pending_and_failed_analyses(self):
        self.create_analysis(AnalysisStatus.PENDING, 'Análise pendente.')
        self.create_analysis(AnalysisStatus.FAILED, 'Análise com falha.')

        response = self.client.get(self.url)

        self.assertContains(response, 'Nenhuma análise concluída ainda.')
        self.assertNotContains(response, 'Análise pendente.')
        self.assertNotContains(response, 'Análise com falha.')

    def test_dashboard_does_not_show_other_user_analysis(self):
        other_user = create_user(email='outro@example.com')
        self.create_analysis(
            AnalysisStatus.COMPLETED,
            'Análise alheia.',
            user=other_user,
        )

        response = self.client.get(self.url)

        self.assertContains(response, 'Nenhuma análise concluída ainda.')
        self.assertNotContains(response, 'Análise alheia.')
