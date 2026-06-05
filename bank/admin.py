from django.contrib import admin

from .forms import TransactionForm
from .models import Account, Transaction


class TransactionInline(admin.TabularInline):
    """
    Exibe transações como inline no formulário da conta.

    TabularInline renderiza as transações em formato de tabela
    dentro da página de edição da Account, permitindo visualizar
    e adicionar transações sem sair da tela da conta.
    """
    model = Transaction
    extra = 1
    fields = ('type', 'amount', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    """
    Admin para o modelo Account.

    list_select_related otimiza as queries ao carregar User
    junto com Account (evita N+1 queries na listagem).
    autocomplete_fields usa o search do UserAdmin para busca.
    """
    list_display = ('user', 'name', 'value')
    list_select_related = ('user',)

    search_fields = ('name', 'user__email')
    autocomplete_fields = ('user',)

    ordering = ('user',)
    inlines = (TransactionInline,)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    """
    Admin para o modelo Transaction.

    Usa o TransactionForm para reaproveitar as validações
    de negócio (saldo insuficiente, valor negativo) também
    na interface administrativa. list_filter permite filtrar
    por tipo (CREDIT/DEBIT) diretamente no admin.
    """
    form = TransactionForm

    list_display = ('id', 'account', 'type', 'amount')
    list_filter = ('type',)
    list_select_related = ('account',)

    autocomplete_fields = ('account',)
    search_fields = ('account',)
    ordering = ('type',)
