from django.shortcuts import render, redirect
from .models import Producto
from rest_framework import viewsets
from .serializers import ProductoSerializer

# Vista para mostrar la lista de productos
def listar_productos(request):
    # Consultar todos los productos
    productos = Producto.objects.all()

    # Enviar datos al template
    return render(request, 'listar.html', {'productos': productos})


# Vista para crear un nuevo producto
def crear_producto(request):
    if request.method == 'POST':
        # Crear producto con datos del formulario
        Producto.objects.create(
            nombre=request.POST['nombre'],
            precio=request.POST['precio'],
            cantidad=request.POST['cantidad']
        )

        # Redireccionar al listado
        return redirect('listar')

    # Mostrar formulario
    return render(request, 'crear.html')


# Vista para eliminar producto
def eliminar_producto(request, id):
    # Buscar producto por ID
    producto = Producto.objects.get(id=id)

    # Eliminar registro
    producto.delete()

    return redirect('listar')


# Vista para editar producto
def editar_producto(request, id):
    # Obtener producto a editar
    producto = Producto.objects.get(id=id)

    if request.method == 'POST':
        # Actualizar datos
        producto.nombre = request.POST['nombre']
        producto.precio = request.POST['precio']
        producto.cantidad = request.POST['cantidad']

        # Guardar cambios
        producto.save()

        return redirect('listar')

    # Mostrar formulario con datos actuales
    return render(request, 'editar.html', {'producto': producto})


# ViewSet para la API REST del modelo Producto
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer