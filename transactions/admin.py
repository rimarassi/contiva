from django.contrib import admin

from transactions.models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        'date',
        'description',
        'user',
        'account',
        'category',
        'transaction_type',
        'amount',
    )
    list_select_related = ('user', 'account', 'category')
    list_filter = ('transaction_type', 'date')
    search_fields = (
        'description',
        'user__email',
        'account__name',
        'category__name',
    )
    date_hierarchy = 'date'
