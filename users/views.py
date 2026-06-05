from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import CustomUserCreationForm


class UserRegisterView(UserPassesTestMixin, CreateView):
    """
    View de registro de novos usuários.

    UserPassesTestMixin impede que usuários já autenticados acessem
    a página de cadastro — se tentarem, são redirecionados ao dashboard.
    CreateView lida automaticamente com a validação e salvamento do form.
    """
    form_class = CustomUserCreationForm
    template_name = 'users/userRegister.html'
    success_url = reverse_lazy('user_login')

    def test_func(self):
        return not self.request.user.is_authenticated

    def handle_no_permission(self):
        return redirect('bank_dashboard')


class UserLoginView(LoginView):
    """
    View de login.

    Utiliza a LoginView do Django que gerencia sessão, validação
    de credenciais e redirecionamento pós-login.
    O template espera um formulário com campos 'username' e 'password'.
    Como USERNAME_FIELD = 'email', o campo 'username' no template
    corresponde ao email do usuário.
    """
    template_name = 'users/userLogin.html'


class UserLogoutView(LogoutView):
    """
    View de logout.

    Faz o logout do usuário e redireciona para a página de login.
    O método é POST por padrão (requer CSRF token) por segurança.
    """
    next_page = reverse_lazy('user_login')
