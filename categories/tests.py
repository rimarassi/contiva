from decimal import Decimal

from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from accounts.models import Account, AccountType
from categories.models import Category, CategoryType
from transactions.models import Transaction, TransactionType
from users.models import User

DUPLICATE_MESSAGE = 'Já existe uma categoria com este nome e tipo.'
PROTECTED_DELETE_MESSAGE = (
    'Não é possível excluir esta categoria porque existem '
    'transações vinculadas a ela.'
)


def create_user(email='dono@example.com'):
    return User.objects.create_user(email=email, password='senha-forte-123')


def create_account(user, name='Conta corrente'):
    return Account.objects.create(
        user=user,
        name=name,
        account_type=AccountType.CHECKING,
        initial_balance=Decimal('500.00'),
    )


def create_category(user, name='Salário', category_type='income'):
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


class CategoryCrudTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.list_url = reverse('categories:list')
        self.create_url = reverse('categories:create')
        self.category = create_category(
            self.user, name='Salário', category_type=CategoryType.INCOME
        )
        self.update_url = reverse(
            'categories:update', args=[self.category.pk]
        )
        self.delete_url = reverse(
            'categories:delete', args=[self.category.pk]
        )

    def test_create_category_persists_owner_and_values(self):
        payload = {
            'name': 'Mercado',
            'category_type': CategoryType.EXPENSE,
        }

        response = self.client.post(self.create_url, payload)

        self.assertRedirects(response, self.list_url)
        category = Category.objects.get(name='Mercado')
        self.assertEqual(category.user, self.user)
        self.assertEqual(category.category_type, CategoryType.EXPENSE)

    def test_list_shows_only_own_categories(self):
        other_user = create_user(email='outro@example.com')
        create_category(
            other_user, name='Categoria alheia', category_type='expense'
        )

        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context['categories']), [self.category]
        )
        self.assertContains(response, 'Salário')
        self.assertNotContains(response, 'Categoria alheia')

    def test_update_category_changes_values(self):
        payload = {
            'name': 'Salário editado',
            'category_type': CategoryType.INCOME,
        }

        response = self.client.post(self.update_url, payload)

        self.assertRedirects(response, self.list_url)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Salário editado')
        self.assertEqual(
            self.category.category_type, CategoryType.INCOME
        )
        self.assertEqual(self.category.user, self.user)

    def test_update_category_can_change_type(self):
        payload = {
            'name': 'Salário',
            'category_type': CategoryType.EXPENSE,
        }

        response = self.client.post(self.update_url, payload)

        self.assertRedirects(response, self.list_url)
        self.category.refresh_from_db()
        self.assertEqual(
            self.category.category_type, CategoryType.EXPENSE
        )

    def test_delete_category_removes_it(self):
        response = self.client.post(self.delete_url)

        self.assertRedirects(response, self.list_url)
        self.assertFalse(
            Category.objects.filter(pk=self.category.pk).exists()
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


class CategoryOwnershipTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.other_user = create_user(email='outro@example.com')
        self.other_category = create_category(
            self.other_user, name='Categoria alheia', category_type='income'
        )
        self.client.force_login(self.user)

    def test_get_update_of_other_user_category_returns_404(self):
        response = self.client.get(
            reverse('categories:update', args=[self.other_category.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_post_delete_of_other_user_category_returns_404(self):
        response = self.client.post(
            reverse('categories:delete', args=[self.other_category.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Category.objects.filter(pk=self.other_category.pk).exists()
        )


class CategoryDuplicateTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.create_url = reverse('categories:create')
        self.category = create_category(
            self.user, name='Salário', category_type=CategoryType.INCOME
        )

    def test_form_rejects_duplicate_name_and_type(self):
        response = self.client.post(
            self.create_url,
            {'name': 'Salário', 'category_type': CategoryType.INCOME},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('name', response.context['form'].errors)
        self.assertIn(
            DUPLICATE_MESSAGE,
            response.context['form'].errors['name'],
        )
        self.assertEqual(
            response.context['form'].non_field_errors(), []
        )
        self.assertEqual(
            Category.objects.filter(
                user=self.user, name='Salário'
            ).count(),
            1,
        )

    def test_same_name_allowed_when_type_differs(self):
        response = self.client.post(
            self.create_url,
            {'name': 'Salário', 'category_type': CategoryType.EXPENSE},
        )

        self.assertRedirects(response, reverse('categories:list'))
        self.assertEqual(
            Category.objects.filter(
                user=self.user, name='Salário'
            ).count(),
            2,
        )

    def test_same_name_and_type_allowed_for_other_user(self):
        other_user = create_user(email='outro@example.com')
        self.client.force_login(other_user)

        response = self.client.post(
            self.create_url,
            {'name': 'Salário', 'category_type': CategoryType.INCOME},
        )

        self.assertRedirects(response, reverse('categories:list'))
        self.assertEqual(
            Category.objects.filter(
                name='Salário', category_type=CategoryType.INCOME
            ).count(),
            2,
        )

    def test_update_keeping_own_name_is_allowed(self):
        response = self.client.post(
            reverse('categories:update', args=[self.category.pk]),
            {
                'name': 'Salário',
                'category_type': CategoryType.INCOME,
            },
        )

        self.assertRedirects(response, reverse('categories:list'))
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, 'Salário')

    def test_database_constraint_rejects_duplicate(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Category.objects.create(
                    user=self.user,
                    name='Salário',
                    category_type=CategoryType.INCOME,
                )


class CategoryProtectedDeletionTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.category = create_category(
            self.user, name='Salário', category_type=CategoryType.INCOME
        )
        account = create_account(self.user)
        create_transaction(
            self.user,
            account,
            self.category,
            Decimal('100.00'),
            TransactionType.INCOME,
        )
        self.delete_url = reverse(
            'categories:delete', args=[self.category.pk]
        )

    def test_delete_category_with_transactions_is_blocked(self):
        response = self.client.post(self.delete_url)

        self.assertRedirects(
            response,
            reverse('categories:list'),
            fetch_redirect_response=False,
        )
        self.assertTrue(
            Category.objects.filter(pk=self.category.pk).exists()
        )

        followup = self.client.get(reverse('categories:list'))
        self.assertContains(followup, PROTECTED_DELETE_MESSAGE)

    def test_success_message_is_shown_on_delete(self):
        category = create_category(
            self.user, name='Livre', category_type='expense'
        )
        response = self.client.post(
            reverse('categories:delete', args=[category.pk])
        )

        self.assertRedirects(
            response,
            reverse('categories:list'),
            fetch_redirect_response=False,
        )
        followup = self.client.get(reverse('categories:list'))
        self.assertContains(
            followup, 'Categoria excluída com sucesso.'
        )
