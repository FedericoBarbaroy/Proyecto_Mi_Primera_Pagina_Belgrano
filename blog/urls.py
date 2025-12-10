from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name="inicio"),
    path('belgrano/', views.belgrano, name="belgrano"),
    path('historia/', views.historia, name="historia"),
    path('jugadores/', views.jugadores, name="jugadores"),
    path('galeria/', views.galeria, name="galeria"),
    path('contacto/', views.contacto, name="contacto"),

    path('crear-jugador/', views.crear_jugador, name="crear_jugador"),
    path('crear-historia/', views.crear_historia, name="crear_historia"),
    path('crear-equipo/', views.crear_equipo, name="crear_equipo"),

    path('buscar-jugador/', views.buscar_jugador, name="buscar_jugador"),
]
