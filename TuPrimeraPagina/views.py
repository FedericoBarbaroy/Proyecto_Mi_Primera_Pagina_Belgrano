from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def belgrano(request):
    return render(request, 'belgrano.html')

def historia(request):
    return render(request, 'historia.html')

def jugadores(request):
    return render(request, 'jugadores.html')

def galeria(request):
    return render(request, 'galeria.html')

def contacto(request):
    return render(request, 'contacto.html')
