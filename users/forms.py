from django import forms
from django.contrib.auth import password_validation
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from core.mixins import StyledFormMixin
from users.models import User


class SignUpForm(StyledFormMixin, UserCreationForm):
    password1 = forms.CharField(
        label='Senha',
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        help_text=password_validation.password_validators_help_text_html(),
    )
    password2 = forms.CharField(
        label='Confirmação de senha',
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        help_text='Digite a mesma senha para confirmação.',
    )

    class Meta:
        model = User
        fields = ('email',)
        labels = {'email': 'Email'}
        widgets = {
            'email': forms.EmailInput(attrs={'autocomplete': 'email'}),
        }
        error_messages = {
            'email': {'unique': 'Já existe um usuário com este email.'},
        }


class EmailAuthenticationForm(StyledFormMixin, AuthenticationForm):
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(
            attrs={'autofocus': True, 'autocomplete': 'email'}
        ),
    )
    password = forms.CharField(
        label='Senha',
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'current-password'}),
    )

    error_messages = {
        'invalid_login': 'Email ou senha inválidos.',
        'inactive': 'Esta conta está inativa.',
    }
