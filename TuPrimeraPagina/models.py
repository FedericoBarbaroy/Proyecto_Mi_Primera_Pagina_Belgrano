from django.db import models

class Jugador(models.Model):
    nombre = models.CharField(max_length=50)
    edad = models.IntegerField()
    posicion = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.nombre} - {self.posicion}"


class Historia(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return self.titulo


class Trofeo(models.Model):
    nombre = models.CharField(max_length=100)
    año = models.IntegerField()
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.año})"
