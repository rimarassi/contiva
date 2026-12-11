from decimal import Decimal

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q, Sum
from django.shortcuts import redirect
from django.utils import timezone
from django.views.generic import TemplateView

from accounts.models import Account
from ai.models import AIAnalysis, AnalysisStatus
from transactions.models import Transaction, TransactionType


class HomeView(TemplateView):
    template_name = 'core/home.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        accounts = list(Account.objects.filter(user=user))
        active_accounts = [
            account for account in accounts if account.is_active
        ]
        total_balance = sum(
            (account.current_balance for account in active_accounts),
            Decimal('0.00'),
        )

        today = timezone.localdate()
        month_start = today.replace(day=1)
        if today.month == 12:
            next_month = month_start.replace(year=today.year + 1, month=1)
        else:
            next_month = month_start.replace(month=today.month + 1)

        month_totals = Transaction.objects.filter(
            user=user,
            date__gte=month_start,
            date__lt=next_month,
        ).aggregate(
            income=Sum(
                'amount',
                filter=Q(transaction_type=TransactionType.INCOME),
            ),
            expense=Sum(
                'amount',
                filter=Q(transaction_type=TransactionType.EXPENSE),
            ),
        )

        context.update({
            'accounts': accounts,
            'total_balance': total_balance,
            'month_income': month_totals['income'] or Decimal('0.00'),
            'month_expense': month_totals['expense'] or Decimal('0.00'),
            'recent_transactions': Transaction.objects.filter(
                user=user
            ).select_related('account', 'category')[:5],
            'latest_ai_analysis': AIAnalysis.objects.filter(
                user=user,
                status=AnalysisStatus.COMPLETED,
            ).first(),
        })
        return context
