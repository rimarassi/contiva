from django.test import TestCase
from django.urls import reverse

from profiles.models import Profile
from users.models import User


def create_user(email='perfil@example.com', password='senha-forte-123'):
    return User.objects.create_user(email=email, password=password)


class ProfileSignalTests(TestCase):
    def test_profile_is_created_when_user_is_created(self):
        user = create_user()

        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_profile_is_accessible_through_related_name(self):
        user = create_user()

        self.assertEqual(user.profile.user, user)

    def test_saving_user_again_does_not_duplicate_profile(self):
        user = create_user()

        user.save()

        self.assertEqual(Profile.objects.filter(user=user).count(), 1)


class ProfileModelTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.profile = self.user.profile

    def test_str_returns_full_name_when_present(self):
        self.profile.full_name = 'Maria Silva'

        self.assertEqual(str(self.profile), 'Maria Silva')

    def test_str_falls_back_to_email(self):
        self.assertEqual(str(self.profile), self.user.email)


class ProfileDetailViewTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.profile = self.user.profile
        self.profile.full_name = 'Maria Silva'
        self.profile.phone = '(11) 99999-0000'
        self.profile.save()
        self.client.force_login(self.user)
        self.url = reverse('profiles:detail')

    def test_detail_shows_full_name_phone_and_email(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Maria Silva')
        self.assertContains(response, '(11) 99999-0000')
        self.assertContains(response, self.user.email)

    def test_detail_shows_placeholder_when_fields_are_empty(self):
        self.profile.full_name = ''
        self.profile.phone = ''
        self.profile.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Não informado', count=2)

    def test_detail_creates_profile_when_it_is_missing(self):
        self.profile.delete()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Profile.objects.filter(user=self.user).exists())


class ProfileUpdateViewTests(TestCase):
    def setUp(self):
        self.user = create_user()
        self.client.force_login(self.user)
        self.url = reverse('profiles:update')
        self.detail_url = reverse('profiles:detail')

    def test_get_form_returns_200(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

    def test_post_updates_full_name_and_phone(self):
        response = self.client.post(
            self.url,
            {'full_name': 'João Souza', 'phone': '(21) 98888-1111'},
        )

        self.assertRedirects(response, self.detail_url)
        profile = Profile.objects.get(user=self.user)
        self.assertEqual(profile.full_name, 'João Souza')
        self.assertEqual(profile.phone, '(21) 98888-1111')

    def test_post_shows_success_message(self):
        response = self.client.post(
            self.url,
            {'full_name': 'João Souza', 'phone': ''},
            follow=True,
        )

        self.assertContains(response, 'Perfil atualizado com sucesso.')

    def test_post_does_not_change_user_email(self):
        email = self.user.email

        self.client.post(
            self.url,
            {
                'full_name': 'João Souza',
                'phone': '',
                'email': 'outro@example.com',
            },
        )

        self.user.refresh_from_db()
        self.assertEqual(self.user.email, email)

    def test_update_creates_profile_when_it_is_missing(self):
        Profile.objects.filter(user=self.user).delete()

        response = self.client.post(
            self.url,
            {'full_name': 'Perfil Recriado', 'phone': ''},
        )

        self.assertRedirects(response, self.detail_url)
        self.assertEqual(
            Profile.objects.get(user=self.user).full_name,
            'Perfil Recriado',
        )


class ProfileAccessTests(TestCase):
    def test_anonymous_user_is_redirected_to_login(self):
        for url in (
            reverse('profiles:detail'),
            reverse('profiles:update'),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)
                self.assertIn(reverse('users:login'), response.url)
