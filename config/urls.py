from django.contrib import admin
from django.urls import include, path 
from django.conf import settings

urlpatterns = [
    path("admin/", admin.site.urls), 
    path ("", include("core.urls")),
    path("accounts/", include("accounts.urls")), # Rotas personalizadas de login/cadastro/logout
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns += [
        path('__debug__/', include(debug_toolbar.urls)),
    ] 