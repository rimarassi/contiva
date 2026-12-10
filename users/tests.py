from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from profiles.models import Profile
from users.forms import SignUpForm

User = get_user_model()

PASSWORD = 'SenhaForte123!'
DUPLICATE_EMAIL_MESSAGE = 'Já existe um usuário com este email.'
INVALID_LOGIN_MESSAGE = 'Email ou senha inválidos.'


def create_user(email='usuario@example.com', password=PASSWORD):
    """Cria um usuário comum para reutilização nos testes."""
    return User.objects.create_user(email=email, password=password)


class UserManagerTests(TestCase):
    def test_create_user_persists_and_hashes_password(self):
        user = create_user()

        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(user.email, 'usuario@example.com')
        self.assertTrue(user.check_password(PASSWORD))
        self.assertNotEqual(user.password, PASSWORD)

    def test_create_user_normalizes_email(self):
        user = create_user(email='Usuario@EXAMPLE.COM')

        self.assertEqual(user.email, 'Usuario@example.com')
        self.assertEqual(
            User.objects.get(pk=user.pk).email,
            'Usuario@example.com',
        )

    def test_create_user_is_active_by_default(self):
        user = create_user()

        self.assertTrue(user.is_active)

    def test_create_user_without_email_raises_value_error(self):
        with self.assertRaisesMessage(ValueError, 'O email é obrigatório.'):
            User.objects.create_user(email='', password=PASSWORD)

    def test_create_superuser_sets_staff_and_superuser_flags(self):
        user = User.objects.create_superuser(
            email='admin@example.com',
            password=PASSWORD,
        )

        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

    def test_create_superuser_rejects_disabled_flags(self):
        with self.assertRaises(ValueError):
            User.objects.create_superuser(
                email='admin@example.com',
                password=PASSWORD,
                is_staff=False,
            )


class SignUpTests(TestCase):
    def setUp(self):
        self.url = reverse('users:signup')

    def test_form_rejects_duplicate_email(self):
        create_user(email='usuario@example.com')
        data = {
            'email': 'usuario@example.com',
            'password1': PASSWORD,
            'password2': PASSWORD,
        }

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)
        self.assertIn(DUPLICATE_EMAIL_MESSAGE, form.errors['email'])
        self.assertEqual(User.objects.count(), 1)

    def test_sign_up_form_reports_duplicate_email(self):
        create_user(email='usuario@example.com')
        form = SignUpForm(data={
            'email': 'usuario@example.com',
            'password1': PASSWORD,
            'password2': PASSWORD,
        })

        self.assertFalse(form.is_valid())
        self.assertIn(DUPLICATE_EMAIL_MESSAGE, form.errors['email'])

    def test_database_rejects_duplicate_email(self):
        create_user(email='usuario@example.com')

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                create_user(email='usuario@example.com')


class LoginTests(TestCase):
    def setUp(self):
        self.url = reverse('users:login')
        self.user = create_user()

    def test_login_with_valid_credentials_redirects(self):
        response = self.client.post(self.url, {
            'username': self.user.email,
            'password': PASSWORD,
        })

        self.assertRedirects(response, '/dashboard/')
        self.assertEqual(
            self.client.session['_auth_user_id'],
            str(self.user.pk),
        )

    def test_login_with_wrong_password_fails(self):
        response = self.client.post(self.url, {
            'username': self.user.email,
            'password': 'SenhaErrada999!',
        })

        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)
        self.assertIn(
            INVALID_LOGIN_MESSAGE,
            response.context['form'].non_field_errors(),
        )

    def test_login_with_unknown_email_fails(self):
        response = self.client.post(self.url, {
            'username': 'ninguem@example.com',
            'password': PASSWORD,
        })

        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)
        self.assertIn(
            INVALID_LOGIN_MESSAGE,
            response.context['form'].non_field_errors(),
        )

    def test_authenticated_user_is_redirected_from_login(self):
        self.client.force_login(self.user)

        response = self.client.get(self.url)

        self.assertRedirects(response, '/dashboard/')


class ProfileSignalTests(TestCase):
    def test_signup_creates_profile_and_logs_user_in(self):
        response = self.client.post(reverse('users:signup'), {
            'email': 'novo@example.com',
            'password1': PASSWORD,
            'password2': PASSWORD,
        })

        self.assertRedirects(response, '/dashboard/')
        user = User.objects.get(email='novo@example.com')
        self.assertEqual(user.profile.user, user)
        self.assertEqual(
            self.client.session['_auth_user_id'],
            str(user.pk),
        )

    def test_create_user_creates_profile(self):
        user = create_user()

        self.assertTrue(Profile.objects.filter(user=user).exists())
        self.assertEqual(user.profile.user, user)
