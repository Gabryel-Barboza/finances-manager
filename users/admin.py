from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Configuração do admin para o modelo User.

    Utiliza forms customizados que apontam para o modelo User
    (necessário pois herdamos AbstractUser). add_fieldsets define
    quais campos aparecem na tela de criação de usuário no admin.
    """
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm

    list_display = ('id', 'username', 'email')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('username', 'first_name', 'email')

    ordering = ('date_joined',)

    add_fieldsets = (
        (
            'Novo Usuário',
            {
                'classes': ('wide',),
                'fields': ('username', 'email', 'password1', 'password2'),
            },
        ),
    )
