from django.contrib import admin
from django.urls import path, include
from monitores import views
from rest_framework.routers import DefaultRouter

# Router para API
router = DefaultRouter()
router.register(r'productos', views.ProductoViewSet, basename='producto')

urlpatterns = [
    # Panel administrativo
    path('admin/', admin.site.urls),

    # Página principal: listar productos
    path('', views.listar_productos, name='listar'),

    # Crear producto
    path('crear/', views.crear_producto, name='crear'),

    # Eliminar producto por ID
    path('eliminar/<int:id>/', views.eliminar_producto, name='eliminar'),

    # Editar producto por ID
    path('editar/<int:id>/', views.editar_producto, name='editar'),

    # API REST
    path('api/', include(router.urls)),
]