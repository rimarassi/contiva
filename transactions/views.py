from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from accounts.models import Account
from categories.models import Category
from core.mixins import UserOwnedMixin
from transactions.forms import TransactionFilterForm, TransactionForm
from transactions.models import Transaction, TransactionType


class TransactionListView(LoginRequiredMixin, UserOwnedMixin, ListView):
    model = Transaction
    template_name = 'transactions/transaction_list.html'
    context_object_name = 'transactions'
    paginate_by = 10

    def get_filter_form(self):
        return TransactionFilterForm(
            self.request.GET or None,
            user=self.request.user,
        )

    def get_filters(self):
        if not self.filter_form.is_bound:
            return {}
        self.filter_form.is_valid()
        return self.filter_form.cleaned_data

    def get_queryset(self):
        self.filter_form = self.get_filter_form()
        queryset = super().get_queryset().select_related(
            'account',
            'category',
        )

        filters = self.get_filters()
        if filters.get('transaction_type'):
            queryset = queryset.filter(
                transaction_type=filters['transaction_type']
            )
        if filters.get('account'):
            queryset = queryset.filter(account=filters['account'])
        if filters.get('category'):
            queryset = queryset.filter(category=filters['category'])
        if filters.get('start_date'):
            queryset = queryset.filter(date__gte=filters['start_date'])
        if filters.get('end_date'):
            queryset = queryset.filter(date__lte=filters['end_date'])

        return queryset

    def get_active_filters(self):
        filters = self.get_filters()
        active = []

        if filters.get('transaction_type'):
            label = dict(TransactionType.choices).get(
                filters['transaction_type'],
                filters['transaction_type'],
            )
            active.append(f'Tipo: {label}')
        if filters.get('account'):
            active.append(f'Conta: {filters['account'].name}')
        if filters.get('category'):
            active.append(f'Categoria: {filters['category'].name}')
        if filters.get('start_date'):
            active.append(f'De: {filters['start_date']:%d/%m/%Y}')
        if filters.get('end_date'):
            active.append(f'Até: {filters['end_date']:%d/%m/%Y}')

        return active

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = self.filter_form
        context['active_filters'] = self.get_active_filters()
        return context


class TransactionCreateView(LoginRequiredMixin, UserOwnedMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = 'transactions/transaction_form.html'
    success_url = reverse_lazy('transactions:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['needs_setup'] = not (
            Account.objects.filter(user=user).exists()
            and Category.objects.filter(user=user).exists()
        )
        return context

    def form_valid(self, form):
        messages.success(self.request, 'Transação criada com sucesso.')
        return super().form_valid(form)


class TransactionUpdateView(LoginRequiredMixin, UserOwnedMixin, UpdateView):
    model = Transaction
    form_class = TransactionForm
    template_name = 'transactions/transaction_form.html'
    success_url = reverse_lazy('transactions:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        messages.success(self.request, 'Transação atualizada com sucesso.')
        return super().form_valid(form)


class TransactionDeleteView(LoginRequiredMixin, UserOwnedMixin, DeleteView):
    model = Transaction
    template_name = 'transactions/transaction_confirm_delete.html'
    success_url = reverse_lazy('transactions:list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Transação excluída com sucesso.')
        return response
