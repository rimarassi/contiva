from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import Account
from categories.models import Category, CategoryType
from transactions.models import Transaction, TransactionType

AMOUNT_ERROR = 'O valor deve ser maior que zero.'
CATEGORY_TYPE_ERROR = (
    'A categoria selecionada deve ser do mesmo tipo da transação.'
)
DATE_RANGE_ERROR = 'A data final deve ser maior ou igual à data inicial.'


def create_user(email='user@example.com'):
    return get_user_model().objects.create_user(
        email=email,
        password='senha-de-teste-123',
    )


def create_account(user, name='Conta principal'):
    return Account.objects.create(user=user, name=name)


def create_category(user, name, category_type=CategoryType.EXPENSE):
    return Category.objects.create(
        user=user,
        name=name,
        category_type=category_type,
    )


def create_transaction(
    user,
    account,
    category,
    amount=Decimal('100.00'),
    transaction_date=None,
    transaction_type=TransactionType.EXPENSE,
    description='Transação de teste',
):
    return Transaction.objects.create(
        user=user,
        account=account,
        category=category,
        transaction_type=transaction_type,
        amount=amount,
        date=transaction_date or timezone.localdate(),
        description=description,
    )


class TransactionTestBase(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.account = create_account(self.user)
        self.income_category = create_category(
            self.user,
            name='Salário',
            category_type=CategoryType.INCOME,
        )
        self.expense_category = create_category(
            self.user,
            name='Mercado',
            category_type=CategoryType.EXPENSE,
        )

    def transaction_payload(self, **overrides):
        payload = {
            'transaction_type': TransactionType.EXPENSE,
            'account': self.account.pk,
            'category': self.expense_category.pk,
            'amount': '150.00',
            'date': '2026-01-15',
            'description': 'Compra no mercado',
        }
        payload.update(overrides)
        return payload


class TransactionCreateTests(TransactionTestBase):
    def test_create_transaction_redirects_to_list_and_saves(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(),
        )

        self.assertRedirects(response, reverse('transactions:list'))
        transaction = Transaction.objects.get()
        self.assertEqual(transaction.user, self.user)
        self.assertEqual(transaction.account, self.account)
        self.assertEqual(transaction.category, self.expense_category)
        self.assertEqual(
            transaction.transaction_type,
            TransactionType.EXPENSE,
        )
        self.assertEqual(transaction.amount, Decimal('150.00'))
        self.assertEqual(transaction.date, date(2026, 1, 15))
        self.assertEqual(transaction.description, 'Compra no mercado')

    def test_create_form_limits_choices_to_logged_user(self):
        other_user = create_user(email='outro@example.com')
        other_account = create_account(other_user, name='Conta alheia')
        other_category = create_category(
            other_user,
            name='Categoria alheia',
            category_type=CategoryType.EXPENSE,
        )

        response = self.client.get(reverse('transactions:create'))

        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        account_queryset = form.fields['account'].queryset
        category_queryset = form.fields['category'].queryset
        self.assertIn(self.account, account_queryset)
        self.assertIn(self.expense_category, category_queryset)
        self.assertNotIn(other_account, account_queryset)
        self.assertNotIn(other_category, category_queryset)

    def test_reject_zero_amount(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(amount='0'),
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Transaction.objects.exists())
        form = response.context['form']
        self.assertIn('amount', form.errors)
        self.assertFormError(form, 'amount', AMOUNT_ERROR)

    def test_reject_negative_amount(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(amount='-10.00'),
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Transaction.objects.exists())
        form = response.context['form']
        self.assertIn('amount', form.errors)
        self.assertFormError(form, 'amount', AMOUNT_ERROR)

    def test_reject_expense_with_income_category(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(
                transaction_type=TransactionType.EXPENSE,
                category=self.income_category.pk,
            ),
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Transaction.objects.exists())
        form = response.context['form']
        self.assertIn('category', form.errors)
        self.assertFormError(form, 'category', CATEGORY_TYPE_ERROR)
        self.assertContains(response, CATEGORY_TYPE_ERROR)

    def test_reject_income_with_expense_category(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(
                transaction_type=TransactionType.INCOME,
                category=self.expense_category.pk,
            ),
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Transaction.objects.exists())
        form = response.context['form']
        self.assertIn('category', form.errors)
        self.assertFormError(form, 'category', CATEGORY_TYPE_ERROR)


class TransactionFilterTests(TransactionTestBase):
    def setUp(self):
        super().setUp()
        self.second_account = create_account(
            self.user,
            name='Conta secundária',
        )
        self.freelance_category = create_category(
            self.user,
            name='Freelance',
            category_type=CategoryType.INCOME,
        )
        self.rent_category = create_category(
            self.user,
            name='Aluguel',
            category_type=CategoryType.EXPENSE,
        )
        self.salary = create_transaction(
            self.user,
            self.account,
            self.income_category,
            amount=Decimal('3000.00'),
            transaction_date=date(2026, 1, 5),
            transaction_type=TransactionType.INCOME,
            description='Salário de janeiro',
        )
        self.freelance = create_transaction(
            self.user,
            self.account,
            self.freelance_category,
            amount=Decimal('500.00'),
            transaction_date=date(2026, 1, 20),
            transaction_type=TransactionType.INCOME,
            description='Freelance de janeiro',
        )
        self.market = create_transaction(
            self.user,
            self.account,
            self.expense_category,
            amount=Decimal('150.00'),
            transaction_date=date(2026, 1, 10),
            transaction_type=TransactionType.EXPENSE,
            description='Compra no mercado',
        )
        self.rent = create_transaction(
            self.user,
            self.second_account,
            self.rent_category,
            amount=Decimal('1200.00'),
            transaction_date=date(2026, 2, 1),
            transaction_type=TransactionType.EXPENSE,
            description='Aluguel de fevereiro',
        )
        self.pharmacy = create_transaction(
            self.user,
            self.second_account,
            self.expense_category,
            amount=Decimal('80.00'),
            transaction_date=date(2026, 2, 15),
            transaction_type=TransactionType.EXPENSE,
            description='Farmácia',
        )

    def listed_pks(self, response):
        return {
            transaction.pk
            for transaction in response.context['transactions']
        }

    def assert_listed(self, response, *expected):
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            self.listed_pks(response),
            {transaction.pk for transaction in expected},
        )

    def test_filter_by_transaction_type(self):
        response = self.client.get(
            reverse('transactions:list'),
            {'transaction_type': TransactionType.INCOME},
        )

        self.assert_listed(response, self.salary, self.freelance)

    def test_filter_by_account(self):
        response = self.client.get(
            reverse('transactions:list'),
            {'account': self.second_account.pk},
        )

        self.assert_listed(response, self.rent, self.pharmacy)

    def test_filter_by_category(self):
        response = self.client.get(
            reverse('transactions:list'),
            {'category': self.expense_category.pk},
        )

        self.assert_listed(response, self.market, self.pharmacy)

    def test_filter_by_start_date(self):
        response = self.client.get(
            reverse('transactions:list'),
            {'start_date': '2026-01-15'},
        )

        self.assert_listed(
            response,
            self.freelance,
            self.rent,
            self.pharmacy,
        )

    def test_filter_by_end_date(self):
        response = self.client.get(
            reverse('transactions:list'),
            {'end_date': '2026-01-31'},
        )

        self.assert_listed(response, self.salary, self.freelance, self.market)

    def test_filter_by_period(self):
        response = self.client.get(
            reverse('transactions:list'),
            {
                'start_date': '2026-01-01',
                'end_date': '2026-01-31',
            },
        )

        self.assert_listed(response, self.salary, self.freelance, self.market)

    def test_filter_with_start_after_end_adds_form_error(self):
        response = self.client.get(
            reverse('transactions:list'),
            {
                'start_date': '2026-02-01',
                'end_date': '2026-01-01',
            },
        )

        self.assertEqual(response.status_code, 200)
        form = response.context['filter_form']
        self.assertIn('end_date', form.errors)
        self.assertFormError(form, 'end_date', DATE_RANGE_ERROR)
        self.assertContains(response, DATE_RANGE_ERROR)
        own_pks = {
            self.salary.pk,
            self.freelance.pk,
            self.market.pk,
            self.rent.pk,
            self.pharmacy.pk,
        }
        self.assertTrue(self.listed_pks(response).issubset(own_pks))

    def test_filter_form_limits_choices_to_logged_user(self):
        other_user = create_user(email='outro@example.com')
        other_account = create_account(other_user, name='Conta alheia')
        other_category = create_category(
            other_user,
            name='Categoria alheia',
            category_type=CategoryType.EXPENSE,
        )

        response = self.client.get(reverse('transactions:list'))

        self.assertEqual(response.status_code, 200)
        form = response.context['filter_form']
        account_queryset = form.fields['account'].queryset
        category_queryset = form.fields['category'].queryset
        self.assertIn(self.account, account_queryset)
        self.assertIn(self.expense_category, category_queryset)
        self.assertNotIn(other_account, account_queryset)
        self.assertNotIn(other_category, category_queryset)


class TransactionUserIsolationTests(TransactionTestBase):
    def setUp(self):
        super().setUp()
        self.other_user = create_user(email='outro@example.com')
        self.other_account = create_account(
            self.other_user,
            name='Conta alheia',
        )
        self.other_category = create_category(
            self.other_user,
            name='Categoria alheia',
            category_type=CategoryType.EXPENSE,
        )
        self.other_transaction = create_transaction(
            self.other_user,
            self.other_account,
            self.other_category,
            description='Transação alheia',
        )
        self.own_transaction = create_transaction(
            self.user,
            self.account,
            self.expense_category,
            description='Transação própria',
        )

    def test_list_excludes_other_users_transactions(self):
        response = self.client.get(reverse('transactions:list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Transação própria')
        self.assertNotContains(response, 'Transação alheia')
        self.assertEqual(
            self.listed_pks(response),
            {self.own_transaction.pk},
        )

    def listed_pks(self, response):
        return {
            transaction.pk
            for transaction in response.context['transactions']
        }

    def test_update_other_users_transaction_returns_404(self):
        url = reverse(
            'transactions:update',
            args=[self.other_transaction.pk],
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_update_other_users_transaction_post_returns_404(self):
        url = reverse(
            'transactions:update',
            args=[self.other_transaction.pk],
        )

        response = self.client.post(url, self.transaction_payload())

        self.assertEqual(response.status_code, 404)
        self.other_transaction.refresh_from_db()
        self.assertEqual(
            self.other_transaction.description,
            'Transação alheia',
        )

    def test_delete_other_users_transaction_returns_404(self):
        url = reverse(
            'transactions:delete',
            args=[self.other_transaction.pk],
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Transaction.objects.filter(
                pk=self.other_transaction.pk
            ).exists()
        )

    def test_delete_other_users_transaction_post_returns_404(self):
        url = reverse(
            'transactions:delete',
            args=[self.other_transaction.pk],
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Transaction.objects.filter(
                pk=self.other_transaction.pk
            ).exists()
        )

    def test_update_own_transaction(self):
        url = reverse(
            'transactions:update',
            args=[self.own_transaction.pk],
        )

        response = self.client.post(
            url,
            self.transaction_payload(description='Compra atualizada'),
        )

        self.assertRedirects(response, reverse('transactions:list'))
        self.own_transaction.refresh_from_db()
        self.assertEqual(
            self.own_transaction.description,
            'Compra atualizada',
        )
        self.assertEqual(self.own_transaction.user, self.user)

    def test_create_assigns_logged_user_ignoring_posted_owner(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(user=self.other_user.pk),
        )

        self.assertRedirects(response, reverse('transactions:list'))
        transaction = Transaction.objects.get(
            description='Compra no mercado'
        )
        self.assertEqual(transaction.user, self.user)

    def test_create_rejects_other_users_account(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(account=self.other_account.pk),
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('account', response.context['form'].errors)
        self.assertFalse(
            Transaction.objects.filter(
                description='Compra no mercado'
            ).exists()
        )

    def test_create_rejects_other_users_category(self):
        response = self.client.post(
            reverse('transactions:create'),
            self.transaction_payload(category=self.other_category.pk),
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('category', response.context['form'].errors)
        self.assertFalse(
            Transaction.objects.filter(
                description='Compra no mercado'
            ).exists()
        )
