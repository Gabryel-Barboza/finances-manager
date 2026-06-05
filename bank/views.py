from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib import messages

from .models import Account, Transaction
from .forms import TransactionForm


class DashboardView(LoginRequiredMixin, TemplateView):
    """
    View principal do dashboard financeiro.

    LoginRequiredMixin garante que apenas usuários autenticados acessem.
    TemplateView é uma View genérica que renderiza um template.
    O contexto inclui a conta do usuário e as transações recentes.
    """
    template_name = 'bank/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        context['account'] = Account.objects.filter(user=user).first()
        context['transactions'] = Transaction.objects.filter(
            account__user=user
        ).order_by('-created_at')[:10]

        return context


class TransactionCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    """
    View de criação de transações financeiras.

    SuccessMessageMixin exibe uma mensagem flash ao usuário após
    o salvamento bem-sucedido. A validação do formulário acontece
    antes do form ser salvo, garantindo a integridade dos dados.
    """
    template_name = 'bank/transactionForm.html'
    form_class = TransactionForm
    success_message = 'Movimentação financeira realizada!'

    success_url = reverse_lazy('bank_dashboard')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Adiciona multi-tenancy ao formulário e evita a visualização de outras contas
        form.fields['account'].queryset = Account.objects.filter(user=self.request.user)

        return form

    def form_invalid(self, form):
        messages.error(self.request, 'Não foi possível realizar a movimentação. Verifique os erros abaixo.')

        return super().form_invalid(form)
        
    
