from decimal import Decimal

from django.apps import apps
from django.conf import settings
from django.db import models
from django.db.models import Q, Sum


class AccountType(models.TextChoices):
    CHECKING = 'checking', 'Conta corrente'
    SAVINGS = 'savings', 'Poupança'
    WALLET = 'wallet', 'Carteira'
    INVESTMENT = 'investment', 'Investimento'


class Account(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='accounts',
        verbose_name='usuário',
    )
    name = models.CharField('nome', max_length=100)
    account_type = models.CharField(
        'tipo',
        max_length=20,
        choices=AccountType.choices,
        default=AccountType.CHECKING,
    )
    bank_name = models.CharField('banco', max_length=100, blank=True)
    initial_balance = models.DecimalField(
        'saldo inicial',
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00'),
    )
    is_active = models.BooleanField('ativa', default=True)
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'conta'
        verbose_name_plural = 'contas'

    def __str__(self):
        return self.name

    @property
    def current_balance(self):
        try:
            transaction_model = apps.get_model('transactions', 'Transaction')
        except LookupError:
            return self.initial_balance

        totals = transaction_model.objects.filter(account=self).aggregate(
            income=Sum('amount', filter=Q(transaction_type='income')),
            expense=Sum('amount', filter=Q(transaction_type='expense')),
        )
        income = totals['income'] or Decimal('0.00')
        expense = totals['expense'] or Decimal('0.00')
        return self.initial_balance + income - expense
