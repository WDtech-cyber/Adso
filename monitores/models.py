from django.db import models

# Modelo que representa la tabla de productos en la base de datos
class Producto(models.Model):
    # Nombre del producto
    nombre = models.CharField(max_length=100)

    # Precio del producto
    precio = models.FloatField()

    # Cantidad disponible en inventario
    cantidad = models.IntegerField()

    # Retorna el nombre del producto al mostrarlo
    def __str__(self):
        return self.nombre