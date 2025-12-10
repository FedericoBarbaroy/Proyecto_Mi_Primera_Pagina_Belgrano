from django.shortcuts import render

def home(request):
    return render(request, 'inicio.html')

def belgrano(request):
    return render(request, 'belgrano.html')

def historia(request):
    return render(request, 'historia.html')

def jugadores(request):
    return render(request, 'jugadores.html')
