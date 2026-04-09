from rest_framework import serializers
from .models import Producto

# Serializer para convertir el modelo Producto a JSON y viceversa
class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'