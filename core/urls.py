from django.contrib import admin
from django.urls import include, path

# Mapeamento de rotas do projeto.
# admin/  → interface administrativa do Django
# bank/   → módulo financeiro (dashboard, transações)
# users/  → módulo de autenticação (login, registro, logout)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('bank/', include('bank.urls')),
    path('users/', include('users.urls')),
]
