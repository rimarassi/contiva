from django import forms

from accounts.models import Account
from categories.models import Category
from core.mixins import StyledFormMixin
from transactions.models import Transaction, TransactionType


class TransactionForm(StyledFormMixin, forms.ModelForm):
    transaction_type = forms.ChoiceField(
        label='Tipo',
        choices=[('', 'Selecione o tipo'), *TransactionType.choices],
    )

    class Meta:
        model = Transaction
        fields = (
            'transaction_type',
            'account',
            'category',
            'amount',
            'date',
            'description',
        )
        labels = {
            'transaction_type': 'Tipo',
            'account': 'Conta',
            'category': 'Categoria',
            'amount': 'Valor',
            'date': 'Data',
            'description': 'Descrição',
        }
        help_texts = {
            'amount': 'Use sempre um valor maior que zero.',
            'description': 'Um resumo curto do lançamento.',
        }
        widgets = {
            'amount': forms.NumberInput(
                attrs={'step': '0.01', 'min': '0.01'}
            ),
            'date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            ),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['account'].empty_label = 'Selecione uma conta'
        self.fields['category'].empty_label = 'Selecione uma categoria'
        if user is None:
            self.fields['account'].queryset = Account.objects.none()
            self.fields['category'].queryset = Category.objects.none()
        else:
            self.fields['account'].queryset = Account.objects.filter(
                user=user
            )
            self.fields['category'].queryset = Category.objects.filter(
                user=user
            )


class TransactionFilterForm(StyledFormMixin, forms.Form):
    transaction_type = forms.ChoiceField(
        label='Tipo',
        required=False,
        choices=[('', 'Todos'), *TransactionType.choices],
    )
    account = forms.ModelChoiceField(
        label='Conta',
        queryset=Account.objects.none(),
        required=False,
        empty_label='Todas as contas',
    )
    category = forms.ModelChoiceField(
        label='Categoria',
        queryset=Category.objects.none(),
        required=False,
        empty_label='Todas as categorias',
    )
    start_date = forms.DateField(
        label='Data inicial',
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
    )
    end_date = forms.DateField(
        label='Data final',
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields['account'].queryset = Account.objects.filter(
                user=user
            )
            self.fields['category'].queryset = Category.objects.filter(
                user=user
            )

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and start_date > end_date:
            self.add_error(
                'end_date',
                'A data final deve ser maior ou igual à data inicial.',
            )

        return cleaned_data
