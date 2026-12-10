from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from accounts.models import Account, AccountType
from categories.models import Category, CategoryType
from transactions.models import Transaction, TransactionType
from users.models import User

PROTECTED_DELETE_MESSAGE = (
    'Não é possível excluir esta conta porque existem '
    'transações vinculadas a ela.'
)


def create_user(email='dono@example.com'):
    return User.objects.create_user(email=email, password='senha-forte-123')


def create_account(user, name='Conta corrente', **kwargs):
    defaults = {
        'account_type': AccountType.CHECKING,
        'bank_name': 'Banco Teste',
        'initial_balance': Decimal('1000.00'),
    }
    defaults.update(kwargs)
    return Account.objects.create(user=user, name=name, **defaults)


def create_category(
    user,
    name='Salário',
    category_type=CategoryType.INCOME,
):
    return Category.objects.create(
        user=user,
        name=name,
        category_type=category_type,
    )


def create_transaction(user, account, category, amount, transaction_type):
    return Transaction.objects.create(
        user=user,
        account=account,
        category=category,
        transaction_type=transaction_type,
        amount=amount,
        description='Transação de teste',
    )


class AccountCrudTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.list_url = reverse('accounts:list')
        self.create_url = reverse('accounts:create')
        self.account = create_account(
            self.user, name='Conta principal'
        )
        self.update_url = reverse(
            'accounts:update', args=[self.account.pk]
        )
        self.delete_url = reverse(
            'accounts:delete', args=[self.account.pk]
        )

    def test_create_account_persists_owner_and_values(self):
        payload = {
            'name': 'Poupança viagem',
            'account_type': AccountType.SAVINGS,
            'bank_name': 'Banco Novo',
            'initial_balance': '2500.75',
            'is_active': 'on',
        }

        response = self.client.post(self.create_url, payload)

        self.assertRedirects(response, self.list_url)
        account = Account.objects.get(name='Poupança viagem')
        self.assertEqual(account.user, self.user)
        self.assertEqual(account.account_type, AccountType.SAVINGS)
        self.assertEqual(account.bank_name, 'Banco Novo')
        self.assertEqual(account.initial_balance, Decimal('2500.75'))
        self.assertTrue(account.is_active)

    def test_create_account_without_bank_name(self):
        payload = {
            'name': 'Carteira',
            'account_type': AccountType.WALLET,
            'bank_name': '',
            'initial_balance': '0.00',
            'is_active': 'on',
        }

        response = self.client.post(self.create_url, payload)

        self.assertRedirects(response, self.list_url)
        account = Account.objects.get(name='Carteira')
        self.assertEqual(account.bank_name, '')
        self.assertEqual(account.user, self.user)

    def test_list_shows_only_own_accounts(self):
        other_user = create_user(email='outro@example.com')
        create_account(other_user, name='Conta alheia')

        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, 200)
        accounts = list(response.context['accounts'])
        self.assertEqual(accounts, [self.account])
        self.assertContains(response, 'Conta principal')
        self.assertNotContains(response, 'Conta alheia')

    def test_update_account_changes_values(self):
        payload = {
            'name': 'Conta renomeada',
            'account_type': AccountType.INVESTMENT,
            'bank_name': 'Banco Editado',
            'initial_balance': '321.10',
            'is_active': 'on',
        }

        response = self.client.post(self.update_url, payload)

        self.assertRedirects(response, self.list_url)
        self.account.refresh_from_db()
        self.assertEqual(self.account.name, 'Conta renomeada')
        self.assertEqual(
            self.account.account_type, AccountType.INVESTMENT
        )
        self.assertEqual(self.account.bank_name, 'Banco Editado')
        self.assertEqual(
            self.account.initial_balance, Decimal('321.10')
        )
        self.assertEqual(self.account.user, self.user)

    def test_delete_account_removes_it(self):
        response = self.client.post(self.delete_url)

        self.assertRedirects(response, self.list_url)
        self.assertFalse(
            Account.objects.filter(pk=self.account.pk).exists()
        )

    def test_get_pages_return_200(self):
        for url in (
            self.list_url,
            self.create_url,
            self.update_url,
            self.delete_url,
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

    def test_anonymous_user_is_redirected_to_login(self):
        self.client.logout()

        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('users:login'), response.url)


class CurrentBalanceTests(TestCase):
    def setUp(self):
        self.user = create_user()
        income_category = create_category(
            self.user, name='Salário', category_type=CategoryType.INCOME
        )
        expense_category = create_category(
            self.user,
            name='Mercado',
            category_type=CategoryType.EXPENSE,
        )
        self.categories = {
            TransactionType.INCOME: income_category,
            TransactionType.EXPENSE: expense_category,
        }

    def make_transaction(self, account, amount, transaction_type):
        return create_transaction(
            self.user,
            account,
            self.categories[transaction_type],
            Decimal(amount),
            transaction_type,
        )

    def test_balance_without_transactions_returns_initial_balance(self):
        account = create_account(
            self.user, initial_balance=Decimal('1500.00')
        )

        self.assertEqual(account.current_balance, Decimal('1500.00'))

    def test_balance_with_income_and_expense(self):
        account = create_account(
            self.user, initial_balance=Decimal('1000.00')
        )
        self.make_transaction(account, '250.50', TransactionType.INCOME)
        self.make_transaction(account, '100.25', TransactionType.EXPENSE)

        self.assertEqual(account.current_balance, Decimal('1150.25'))

    def test_balance_with_multiple_transactions(self):
        account = create_account(
            self.user, initial_balance=Decimal('1000.00')
        )
        self.make_transaction(account, '1200.00', TransactionType.INCOME)
        self.make_transaction(account, '300.50', TransactionType.INCOME)
        self.make_transaction(account, '200.25', TransactionType.EXPENSE)
        self.make_transaction(account, '100.00', TransactionType.EXPENSE)

        self.assertEqual(account.current_balance, Decimal('2200.25'))

    def test_balance_with_zero_initial_balance(self):
        account = create_account(
            self.user, initial_balance=Decimal('0.00')
        )
        self.make_transaction(account, '10.00', TransactionType.INCOME)
        self.make_transaction(account, '4.50', TransactionType.EXPENSE)

        self.assertEqual(account.current_balance, Decimal('5.50'))

    def test_balance_with_negative_initial_balance(self):
        account = create_account(
            self.user, initial_balance=Decimal('-150.00')
        )
        self.make_transaction(account, '100.00', TransactionType.INCOME)

        self.assertEqual(account.current_balance, Decimal('-50.00'))

    def test_balance_ignores_transactions_from_other_accounts(self):
        account = create_account(
            self.user, initial_balance=Decimal('100.00')
        )
        other_account = create_account(
            self.user,
            name='Outra conta',
            initial_balance=Decimal('999.00'),
        )
        self.make_transaction(
            other_account, '50.00', TransactionType.INCOME
        )

        self.assertEqual(account.current_balance, Decimal('100.00'))


class AccountOwnershipTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.other_user = create_user(email='outro@example.com')
        self.other_account = create_account(
            self.other_user, name='Conta alheia'
        )
        self.client.force_login(self.user)
        self.update_url = reverse(
            'accounts:update', args=[self.other_account.pk]
        )
        self.delete_url = reverse(
            'accounts:delete', args=[self.other_account.pk]
        )

    def test_get_update_of_other_user_account_returns_404(self):
        response = self.client.get(self.update_url)

        self.assertEqual(response.status_code, 404)

    def test_get_delete_of_other_user_account_returns_404(self):
        response = self.client.get(self.delete_url)

        self.assertEqual(response.status_code, 404)

    def test_post_update_of_other_user_account_returns_404(self):
        response = self.client.post(
            self.update_url,
            {
                'name': 'Invadida',
                'account_type': AccountType.CHECKING,
                'bank_name': '',
                'initial_balance': '0.00',
                'is_active': 'on',
            },
        )

        self.assertEqual(response.status_code, 404)
        self.other_account.refresh_from_db()
        self.assertEqual(self.other_account.name, 'Conta alheia')

    def test_post_delete_of_other_user_account_returns_404(self):
        response = self.client.post(self.delete_url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Account.objects.filter(pk=self.other_account.pk).exists()
        )

    def test_list_does_not_show_other_user_account(self):
        response = self.client.get(reverse('accounts:list'))

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(self.other_account, response.context['accounts'])
        self.assertNotContains(response, 'Conta alheia')


class AccountProtectedDeletionTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.account = create_account(self.user, name='Conta vinculada')
        category = create_category(
            self.user, name='Salário', category_type=CategoryType.INCOME
        )
        create_transaction(
            self.user,
            self.account,
            category,
            Decimal('100.00'),
            TransactionType.INCOME,
        )
        self.delete_url = reverse(
            'accounts:delete', args=[self.account.pk]
        )

    def test_delete_account_with_transactions_is_blocked(self):
        response = self.client.post(self.delete_url)

        self.assertRedirects(
            response,
            reverse('accounts:list'),
            fetch_redirect_response=False,
        )
        self.assertTrue(
            Account.objects.filter(pk=self.account.pk).exists()
        )

        followup = self.client.get(reverse('accounts:list'))
        self.assertContains(followup, PROTECTED_DELETE_MESSAGE)

    def test_success_message_is_shown_on_delete(self):
        account = create_account(self.user, name='Conta livre')
        response = self.client.post(
            reverse('accounts:delete', args=[account.pk])
        )

        self.assertRedirects(
            response,
            reverse('accounts:list'),
            fetch_redirect_response=False,
        )
        followup = self.client.get(reverse('accounts:list'))
        self.assertContains(followup, 'Conta excluída com sucesso.')
