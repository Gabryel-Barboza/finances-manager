from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import User


class CustomUserCreationForm(UserCreationForm):
    """
    Formulário de cadastro de usuário.

    Herda do UserCreationForm do Django e aponta para o nosso
    modelo customizado User. Os campos 'username' e 'email' são
    exibidos no formulário; 'password1' e 'password2' são
    adicionados automaticamente pelo Django para validação.
    """
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username',
            'email',
        )


class CustomUserChangeForm(UserChangeForm):
    """
    Formulário de edição de usuário no admin.

    Herda do UserChangeForm e expõe todos os campos do modelo
    User para edição via interface administrativa.
    """
    class Meta(UserChangeForm.Meta):
        model = User
        fields = '__all__'
