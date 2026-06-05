from django.db.models import F
from django.db.models.signals import post_save
from django.dispatch import receiver

from users.models import User

from .models import Account, Transaction, TransactionType


@receiver(post_save, sender=User)
def auto_create_account(sender, instance, created, **kwargs):
    """
    Cria automaticamente uma conta inicial para novos usuários.

    Sempre que um usuário é criado (created=True), uma Account
    com saldo zero é gerada automaticamente, evitando que o
    usuário precise criar contas manualmente.
    """
    if created:
        Account.objects.create(user=instance, name='Conta inicial', value=0.0)


@receiver(post_save, sender=Transaction)
def update_account_balance(sender, instance, created, **kwargs):
    """
    Atualiza o saldo da conta quando uma transação é criada.

    Usa F() expressions para evitar race conditions em atualizações
    concorrentes. CREDIT aumenta o saldo, DEBIT diminui.
    O signal só processa transações recém-criadas (created=True)
    para evitar duplicidade em edições.
    """
    if created and instance.account:
        account = instance.account

        if instance.type == TransactionType.CREDIT:
            account.value = F('value') + instance.amount
        elif instance.type == TransactionType.DEBIT:
            account.value = F('value') - instance.amount

        account.save()
