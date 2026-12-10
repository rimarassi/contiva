from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import Account
from categories.models import Category
from transactions.models import Transaction
from users.models import User

PASSWORD = 'senhaSegura123'


def create_user(email='usuario@example.com', password=PASSWORD):
    return User.objects.create_user(email=email, password=password)


def create_account(
    user,
    name='Conta',
    initial_balance=Decimal('0.00'),
    is_active=True,
):
    return Account.objects.create(
        user=user,
        name=name,
        initial_balance=initial_balance,
        is_active=is_active,
    )


def create_category(user, name='Categoria', category_type='expense'):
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
    date,
    transaction_type='expense',
    description='Transação',
):
    return Transaction.objects.create(
        user=user,
        account=account,
        category=category,
        transaction_type=transaction_type,
        amount=amount,
        date=date,
        description=description,
    )


class DashboardTotalsTests(TestCase):
    def test_dashboard_totals_consider_only_active_accounts(self):
        user = create_user(email='totais@example.com')
        active_one = create_account(
            user,
            name='Conta corrente',
            initial_balance=Decimal('1000.00'),
        )
        active_two = create_account(
            user,
            name='Poupança',
            initial_balance=Decimal('500.00'),
        )
        inactive = create_account(
            user,
            name='Conta antiga',
            initial_balance=Decimal('300.00'),
            is_active=False,
        )
        income_category = create_category(
            user,
            name='Salário',
            category_type='income',
        )
        expense_category = create_category(
            user,
            name='Mercado',
            category_type='expense',
        )
        today = timezone.localdate()
        month_start = today.replace(day=1)
        previous_month_day = month_start - timedelta(days=1)

        create_transaction(
            user,
            active_one,
            income_category,
            Decimal('200.00'),
            month_start,
            transaction_type='income',
        )
        create_transaction(
            user,
            active_two,
            expense_category,
            Decimal('50.00'),
            today,
        )
        create_transaction(
            user,
            active_one,
            expense_category,
            Decimal('100.00'),
            previous_month_day,
        )
        create_transaction(
            user,
            inactive,
            income_category,
            Decimal('150.00'),
            month_start,
            transaction_type='income',
        )

        self.client.force_login(user)
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['total_balance'],
            Decimal('1550.00'),
        )
        self.assertEqual(
            # Totais mensais não filtram contas inativas.
            response.context['month_income'],
            Decimal('350.00'),
        )
        self.assertEqual(
            response.context['month_expense'],
            Decimal('50.00'),
        )
        accounts = list(response.context['accounts'])
        self.assertEqual(len(accounts), 3)
        self.assertIn(inactive, accounts)
        self.assertEqual(
            inactive.current_balance,
            Decimal('450.00'),
        )

    def test_recent_transactions_are_limited_and_ordered(self):
        user = create_user(email='recentes@example.com')
        account = create_account(user)
        category = create_category(user)
        today = timezone.localdate()
        transactions = []
        for index in range(7):
            transactions.append(
                create_transaction(
                    user,
                    account,
                    category,
                    Decimal('10.00'),
                    today - timedelta(days=index),
                    description=f'Transação {index}',
                )
            )

        self.client.force_login(user)
        response = self.client.get(reverse('dashboard'))

        recent = list(response.context['recent_transactions'])
        self.assertEqual(len(recent), 5)
        self.assertEqual(
            [transaction.pk for transaction in recent],
            [transaction.pk for transaction in transactions[:5]],
        )

    def test_dashboard_totals_are_zero_without_data(self):
        user = create_user(email='vazio@example.com')

        self.client.force_login(user)
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['total_balance'],
            Decimal('0.00'),
        )
        self.assertEqual(
            response.context['month_income'],
            Decimal('0.00'),
        )
        self.assertEqual(
            response.context['month_expense'],
            Decimal('0.00'),
        )
        self.assertEqual(list(response.context['accounts']), [])
        self.assertEqual(
            list(response.context['recent_transactions']),
            [],
        )


class AccessControlTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.account = create_account(self.user)
        self.category = create_category(self.user)
        self.transaction = create_transaction(
            self.user,
            self.account,
            self.category,
            Decimal('10.00'),
            timezone.localdate(),
        )

    def assert_login_redirect(self, url):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        login_url = reverse('users:login')
        self.assertTrue(response.url.startswith(login_url))
        self.assertIn('next=', response.url)

    def assert_login_redirects(self, urls):
        for url in urls:
            with self.subTest(url=url):
                self.assert_login_redirect(url)

    def test_dashboard_requires_login(self):
        self.assert_login_redirect(reverse('dashboard'))

    def test_account_routes_require_login(self):
        self.assert_login_redirects([
            reverse('accounts:list'),
            reverse('accounts:create'),
            reverse('accounts:update', args=[self.account.pk]),
            reverse('accounts:delete', args=[self.account.pk]),
        ])

    def test_category_routes_require_login(self):
        self.assert_login_redirects([
            reverse('categories:list'),
            reverse('categories:create'),
            reverse('categories:update', args=[self.category.pk]),
            reverse('categories:delete', args=[self.category.pk]),
        ])

    def test_transaction_routes_require_login(self):
        self.assert_login_redirects([
            reverse('transactions:list'),
            reverse('transactions:create'),
            reverse('transactions:update', args=[self.transaction.pk]),
            reverse('transactions:delete', args=[self.transaction.pk]),
        ])

    def test_profile_routes_require_login(self):
        self.assert_login_redirects([
            reverse('profiles:detail'),
            reverse('profiles:update'),
        ])


class HomeViewTests(TestCase):
    def test_authenticated_user_is_redirected_to_dashboard(self):
        user = create_user()
        self.client.force_login(user)

        response = self.client.get(reverse('home'))

        self.assertRedirects(
            response,
            reverse('dashboard'),
            fetch_redirect_response=False,
        )

    def test_anonymous_user_sees_home_page(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/home.html')
