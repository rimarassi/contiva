from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from accounts.forms import AccountForm
from accounts.models import Account
from core.mixins import UserOwnedMixin


class AccountListView(LoginRequiredMixin, UserOwnedMixin, ListView):
    model = Account
    template_name = 'accounts/account_list.html'
    context_object_name = 'accounts'


class AccountCreateView(LoginRequiredMixin, UserOwnedMixin, CreateView):
    model = Account
    form_class = AccountForm
    template_name = 'accounts/account_form.html'
    success_url = reverse_lazy('accounts:list')

    def form_valid(self, form):
        messages.success(self.request, 'Conta criada com sucesso.')
        return super().form_valid(form)


class AccountUpdateView(LoginRequiredMixin, UserOwnedMixin, UpdateView):
    model = Account
    form_class = AccountForm
    template_name = 'accounts/account_form.html'
    success_url = reverse_lazy('accounts:list')

    def form_valid(self, form):
        messages.success(self.request, 'Conta atualizada com sucesso.')
        return super().form_valid(form)


class AccountDeleteView(LoginRequiredMixin, UserOwnedMixin, DeleteView):
    model = Account
    template_name = 'accounts/account_confirm_delete.html'
    success_url = reverse_lazy('accounts:list')

    def form_valid(self, form):
        try:
            response = super().form_valid(form)
        except ProtectedError:
            messages.error(
                self.request,
                'Não é possível excluir esta conta porque existem '
                'transações vinculadas a ela.',
            )
            return redirect(self.success_url)
        messages.success(self.request, 'Conta excluída com sucesso.')
        return response
