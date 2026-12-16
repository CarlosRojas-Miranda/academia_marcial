from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # CRUD de clases
    path("", views.lista, name="lista"),
    path("clases/nueva/", views.crear, name="crear"),
    path("clases/<int:id>/editar/", views.editar, name="editar"),
    path("clases/<int:id>/eliminar/", views.eliminar, name="eliminar"),
    # Sesión: iniciar, cerrar y crear cuenta
    path("login/", auth_views.LoginView.as_view(template_name="academia/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("registro/", views.registro, name="registro"),
]
