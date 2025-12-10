from django.shortcuts import render
from .models import Jugador, Historia, Equipo

def inicio(request):
    return render(request, "inicio.html")

def belgrano(request):
    return render(request, "belgrano.html")

def historia(request):
    return render(request, "historia.html")

def jugadores(request):
    return render(request, "jugadores.html")

def galeria(request):
    return render(request, "galeria.html")

def contacto(request):
    return render(request, "contacto.html")

# Formularios (los hacemos bien después)
def crear_jugador(request):
    return render(request, "crear_jugador.html")

def crear_historia(request):
    return render(request, "crear_historia.html")

def crear_equipo(request):
    return render(request, "crear_equipo.html")

def buscar_jugador(request):
    return render(request, "buscar_jugador.html")
