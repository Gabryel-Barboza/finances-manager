from django import forms

from .models import Account, Transaction, TransactionType


class TransactionForm(forms.ModelForm):
    """
    Formulário de criação de transações com validações customizadas.

    Validações implementadas:
    - clean_amount:  impede valores negativos ou zerados
    - clean:         impede débitos com saldo insuficiente na conta

    OBS: A validação de saldo insuficiente considera o saldo ANTES
    da transação ser processada, já que o saldo só é atualizado
    via signal após o salvamento.
    """
    class Meta:
        model = Transaction
        fields = ('amount', 'type', 'account')

    def clean(self):
        """
        Validação cruzada entre campos.

        Verifica se, em caso de débito, a conta tem saldo suficiente
        para cobrir o valor da transação. Esta validação ocorre após
        os validadores individuais de cada campo.
        """
        cleaned_data = super().clean()

        account = cleaned_data.get('account')
        amount = cleaned_data.get('amount')
        transaction_type = cleaned_data.get('type')

        if not account or not amount or not transaction_type:
            return cleaned_data

        if transaction_type == TransactionType.DEBIT:
            if amount > account.value:
                raise forms.ValidationError(
                    'Impossível completar a transação, saldo insuficiente.'
                )

        return cleaned_data

    def clean_amount(self):
        """
        Validação individual do campo amount.

        Garante que o valor da transação seja positivo.
        O valor zerado ou negativo é rejeitado antes da validação cruzada.
        """
        amount = self.cleaned_data.get('amount')

        if amount <= 0:
            raise forms.ValidationError(
                'O saldo inserido é inválido e não pode ser negativo.'
            )

        return amount
