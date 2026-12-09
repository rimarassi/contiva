from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist, ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class TransactionType(models.TextChoices):
    INCOME = 'income', 'Entrada'
    EXPENSE = 'expense', 'Saída'


class Transaction(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transactions',
        verbose_name='usuário',
    )
    account = models.ForeignKey(
        'accounts.Account',
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='conta',
    )
    category = models.ForeignKey(
        'categories.Category',
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='categoria',
    )
    transaction_type = models.CharField(
        'tipo',
        max_length=20,
        choices=TransactionType.choices,
    )
    amount = models.DecimalField(
        'valor',
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(
                Decimal('0.01'),
                message='O valor deve ser maior que zero.',
            ),
        ],
    )
    date = models.DateField('data', default=timezone.localdate)
    description = models.CharField('descrição', max_length=255)
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'transação'
        verbose_name_plural = 'transações'

    def __str__(self):
        return self.description

    def clean(self):
        super().clean()
        if not (self.category_id and self.transaction_type):
            return

        try:
            category_type = self.category.category_type
        except ObjectDoesNotExist:
            return

        if category_type != self.transaction_type:
            raise ValidationError({
                'category': (
                    'A categoria selecionada deve ser do mesmo tipo '
                    'da transação.'
                ),
            })
