import uuid

from django.db import models

from users.models import User


# Create your models here.
class Account(models.Model):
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


class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        CREDIT = 'CREDIT', 'Crédito'
        DEBIT = 'DEBIT', 'Débito'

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
