from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = "accounts"

# URLs relacionadas a autenticação (cadastro, login e logout)
urlpatterns = [
    path('cadastro/', views.cadastro_view, name='cadastro'),  # formulário de cadastro
    path('login/', views.login_view, name='login'),  # página de login
]

# Logout usando a view padrão do Django
urlpatterns += [
    # Após deslogar, o usuário será redirecionado para a página de login
    path('logout/', LogoutView.as_view(next_page='accounts:login'), name='logout'),
]
