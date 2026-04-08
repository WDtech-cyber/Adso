from django.shortcuts import render
from .models import Producto
from django.shortcuts import render, redirect

def listar_productos(request):
    productos = Producto.objects.all()
    return render(request, 'listar.html', {'productos': productos})

def crear_producto(request):
    if request.method == 'POST':
        Producto.objects.create(
            nombre=request.POST['nombre'],
            precio=request.POST['precio'],
            cantidad=request.POST['cantidad']
        )
        return redirect('listar')

    return render(request, 'crear.html')

def eliminar_producto(request, id):
    producto = Producto.objects.get(id=id)
    producto.delete()
    return redirect('listar')

def editar_producto(request, id):
    producto = Producto.objects.get(id=id)

    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.precio = request.POST['precio']
        producto.cantidad = request.POST['cantidad']
        producto.save()
        return redirect('listar')

    return render(request, 'editar.html', {'producto': producto})