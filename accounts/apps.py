from django.apps import AppConfig

# Configuração básica do app 'accounts' usada pelo Django
class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'  # tipo padrão para IDs automáticos
    name = 'accounts'  # nome do aplicativo registrado no projeto
