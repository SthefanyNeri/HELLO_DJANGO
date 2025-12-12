from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = "accounts"
urlpatterns = [
    path('cadastro/', views.cadastro_view, name='cadastro'), 
    path('login/', views.login_view, name='login'),
]

urlpatterns += [
    path('logout/', LogoutView.as_view(next_page='accounts:login'), name='logout'),
]