from django.db import models

class Jugador(models.Model):
    nombre = models.CharField(max_length=40)
    apellido = models.CharField(max_length=40)
    numero = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} {self.apellido} - Nº {self.numero}"


class Historia(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()

    def __str__(self):
        return self.titulo


class Equipo(models.Model):
    nombre = models.CharField(max_length=50)
    fundacion = models.IntegerField()

    def __str__(self):
        return self.nombre
