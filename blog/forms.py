from django.shortcuts import render, redirect
from .models import Jugador, Historia, Equipo
from .forms import JugadorForm, HistoriaForm, EquipoForm

def inicio(request):
    return render(request, "inicio.html")


def belgrano(request):
    return render(request, "belgrano.html")


def historia(request):
    historias = Historia.objects.all()
    return render(request, "historia.html", {"historias": historias})


def jugadores(request):
    jugadores = Jugador.objects.all()
    return render(request, "jugadores.html", {"jugadores": jugadores})


def galeria(request):
    return render(request, "galeria.html")


def contacto(request):
    return render(request, "contacto.html")


# ---------- FORMULARIOS PARA CREAR DATOS ----------
def crear_jugador(request):
    if request.method == "POST":
        form = JugadorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("jugadores")
    else:
        form = JugadorForm()

    return render(request, "crear_jugador.html", {"form": form})


def crear_historia(request):
    if request.method == "POST":
        form = HistoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("historia")
    else:
        form = HistoriaForm()

    return render(request, "crear_historia.html", {"form": form})


def crear_equipo(request):
    if request.method == "POST":
        form = EquipoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("belgrano")
    else:
        form = EquipoForm()

    return render(request, "crear_equipo.html", {"form": form})


# ---------- BUSCADOR ----------
def buscar_jugador(request):
    resultados = []
    if request.GET.get("nombre"):
        nombre = request.GET["nombre"]
        resultados = Jugador.objects.filter(nombre__icontains=nombre)

    return render(request, "buscar_jugador.html", {"resultados": resultados})
