from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("belgrano/", views.belgrano, name="belgrano"),
    path("historia/", views.historia, name="historia"),
    path("jugadores/", views.jugadores, name="jugadores"),
]
