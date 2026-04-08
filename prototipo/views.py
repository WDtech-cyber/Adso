from django.shortcuts import render, redirect
from .models import Monitor

# Mostrar lista de monitores
def listar_monitores(request):
    monitores = Monitor.objects.all()
    return render(request, 'listar.html', {'monitores': monitores})

# Crear monitor
def crear_monitor(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        marca = request.POST['marca']
        precio = request.POST['precio']

        Monitor.objects.create(
            nombre=nombre,
            marca=marca,
            precio=precio
        )

        return redirect('listar')

    return render(request, 'crear.html')