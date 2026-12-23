
from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("filtros/", views.filtros, name="filtros"),
    path("ciclos/", views.ciclos, name="ciclos"),
    path("componentes/", views.componentes, name="componentes"),
]
