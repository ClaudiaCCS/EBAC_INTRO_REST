from django.urls import path
from .views import ProductAPIView

urlpatterns = [
    # Consultar todos los productos y crear uno nuevo
    path('productos/', ProductAPIView.as_view(), name='productos'),

    # Consultar, actualizar o eliminar un producto específico
    path('productos/<int:pk>/', ProductAPIView.as_view(), name='producto-detalle'),
]