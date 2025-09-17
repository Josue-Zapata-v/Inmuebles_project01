from django.db import models

# Create your models here
class Propietarios(models.Model):
    nombre = models.CharField(max_length=100)
    dni = models.CharField(max_length=8)

    def __str__(self):
        return self.nombre
    
class Propiedades(models.Model):
    direccion = models.CharField(max_length=100)
    precio =models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=100)
    propietarios = models.ForeignKey(Propietarios, on_delete=models.CASCADE, related_name='propiedades', null=True, blank=True)
    
    def __str__(self):
        return self.direccion
    
    