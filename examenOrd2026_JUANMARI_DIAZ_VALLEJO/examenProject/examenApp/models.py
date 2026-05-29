from django.db import models

# Create your models here.

class Joven(models.Model):
    nombre_completo = models.CharField(max_length=50)
    telefono = models.CharField(max_length=6)
    dni = models.CharField(max_length=9)
    fecha_alta = models.DateField(auto_now=True)
    edad = models.IntegerField()
    emancipado = models.BooleanField()
    
    def __str__(self):
        return self.nombre_completo
    
class Solicitud(models.Model):
    mes = models.CharField(max_length=50)
    tipo_vivienda = models.CharField(max_length=50)
    fecha_solicitud = models.DateField(auto_now=False)
    precio_mensual = models.DecimalField(max_digits=5, decimal_places=2)
    joven = models.ForeignKey(Joven, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.mes} {self.tipo_vivienda} {self.fecha_solicitud} {self.precio_mensual} {self.joven}"
