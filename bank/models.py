import uuid

from django.db import models

from users.models import User


class Account(models.Model):
    """
    Representa uma conta financeira do usuário.

    Cada conta possui um saldo (value) que é atualizado automaticamente
    via signals sempre que uma transação é criada. O relacionamento com
    User é opcional (SET_NULL) para preservar o histórico caso o usuário
    seja removido.
    """
    id = models.UUIDField(
        'Identificador', primary_key=True, editable=False, default=uuid.uuid4
    )
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        verbose_name='Dono da conta',
        related_name='accounts',
        null=True,
        blank=True,
    )
    name = models.CharField('Nome da conta', max_length=100)
    value = models.DecimalField('Saldo', decimal_places=2, max_digits=12)

    class Meta:
        verbose_name = 'Conta'
        verbose_name_plural = 'Contas'


class TransactionType(models.TextChoices):
    """
    Enumeração dos tipos de transação.

    CREDIT → entrada de dinheiro (aumenta o saldo da conta)
    DEBIT  → saída de dinheiro (diminui o saldo da conta)
    """
    CREDIT = 'CREDIT', 'Crédito'
    DEBIT = 'DEBIT', 'Débito'


class Transaction(models.Model):
    """
    Registra uma movimentação financeira.

    Cada transação é vinculada a uma Account e pode ser do tipo
    CREDIT ou DEBIT. O campo created_at é preenchido automaticamente
    no momento da criação. O saldo da conta vinculada é atualizado
    automaticamente via signals (bank/signals.py).
    """
    id = models.UUIDField(
        'Identificador', primary_key=True, editable=False, default=uuid.uuid4
    )
    account = models.ForeignKey(
        Account,
        on_delete=models.SET_NULL,
        verbose_name='Conta',
        related_name='transactions',
        null=True,
        blank=True,
    )
    type = models.CharField(
        'Tipo de pagamento', choices=TransactionType, default=TransactionType.CREDIT
    )
    amount = models.DecimalField('Valor da transação', max_digits=12, decimal_places=2)
    created_at = models.DateTimeField('Horário da transação', auto_now_add=True)

    class Meta:
        verbose_name = 'Transação'
        verbose_name_plural = 'Transações'
