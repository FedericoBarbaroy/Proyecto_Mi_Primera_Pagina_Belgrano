from django.shortcuts import render

def belgrano(request):
    return render(request, "belgrano/belgrano.html")
