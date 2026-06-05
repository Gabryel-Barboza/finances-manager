from django import forms

from .models import Account, Transaction


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ('amount', 'type', 'account')

    def clean(self): ...

    def clean_amount(self): ...
