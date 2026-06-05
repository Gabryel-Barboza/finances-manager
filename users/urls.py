from django.urls import path

from .views import UserLoginView, UserLogoutView, UserRegisterView

# Rotas de autenticação do sistema.
# login/       → formulário de login (redirect_authenticated_user redireciona
#                usuários logados para o dashboard)
# register/    → página de cadastro de novo usuário
# logout/      → encerra a sessão (requer POST via CSRF token)
urlpatterns = [
    path(
        'login/',
        UserLoginView.as_view(redirect_authenticated_user=True),
        name='user_login',
    ),
    path(
        'register/',
        UserRegisterView.as_view(),
        name='user_register',
    ),
    path('logout/', UserLogoutView.as_view(), name='user_logout'),
]
