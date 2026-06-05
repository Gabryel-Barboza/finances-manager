from django.contrib import admin

from .models import Account, Transaction

# Register your models here.


class TransactionInline(admin.TabularInline):
    model = Transaction
    extra = 1
    fields = ('type', 'amount', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'value')
    list_select_related = ('user',)

    search_fields = ('name',)
    autocomplete_fields = ('user',)

    ordering = ('user',)
    inlines = (TransactionInline,)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('account', 'type', 'amount')
    list_filter = ('type',)
    list_select_related = ('account',)

    autocomplete_fields = ('account',)
    search_fields = ('account',)
    ordering = ('type',)
