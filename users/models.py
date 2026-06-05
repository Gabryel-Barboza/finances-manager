import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Modelo de usuário customizado.

    Substitui o username padrão do Django pelo email como campo de
    autenticação principal (USERNAME_FIELD = 'email'), permitindo
    login único via email. O campo username ainda existe, mas não
    é o identificador de login.

    O uso de UUID como primary key previne enumeração de usuários
    e é uma prática recomendada para escalabilidade.
    """
    id = models.UUIDField(
        'Identificador', primary_key=True, editable=False, default=uuid.uuid4
    )
    email = models.EmailField('Email', unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ('username',)

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
