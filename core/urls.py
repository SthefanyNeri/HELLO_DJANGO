from django.urls import path
from . import views

# Namespace do app para evitar conflitos de nomes em outros apps
app_name = "core"

# Mapeamento das URLs do app core
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"), 
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),  
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),  
    path("<int:question_id>/vote/", views.vote, name="vote"),  
]
