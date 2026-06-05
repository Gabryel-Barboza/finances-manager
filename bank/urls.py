from django.urls import path

from .views import DashboardView, TransactionCreateView

# Rotas do módulo financeiro (bank).
# ''                    → dashboard principal com saldo e extrato
# transactions/create/  → formulário de nova transação
urlpatterns = [
    path('', DashboardView.as_view(), name='bank_dashboard'),
    path(
        'transactions/create/',
        TransactionCreateView.as_view(),
        name='create_transaction',
    ),
]
