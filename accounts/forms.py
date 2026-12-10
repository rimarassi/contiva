from django import forms

from accounts.models import Account
from core.mixins import StyledFormMixin


class AccountForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Account
        fields = (
            'name',
            'account_type',
            'bank_name',
            'initial_balance',
            'is_active',
        )
        labels = {
            'name': 'Nome da conta',
            'account_type': 'Tipo',
            'bank_name': 'Banco',
            'initial_balance': 'Saldo inicial',
            'is_active': 'Conta ativa',
        }
        help_texts = {
            'bank_name': 'Opcional.',
            'initial_balance': 'Saldo da conta antes das transações registradas.',
            'is_active': (
                'Contas inativas continuam visíveis, mas não entram no '
                'saldo total.'
            ),
        }
        widgets = {
            'initial_balance': forms.NumberInput(attrs={'step': '0.01'}),
        }
