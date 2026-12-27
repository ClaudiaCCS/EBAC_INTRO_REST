from django.urls import path, include
from .views import ProductAPIView, ProductViewSet

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(
    "productos",
    ProductViewSet,
    basename="ecommerce-product"
)

urlpatterns = [
    # Consultar todos los productos y crear uno nuevo
    path('api-view/productos/', ProductAPIView.as_view(), name='productos'),

    # Consultar, actualizar o eliminar un producto específico
    path('api-view/productos/<int:pk>/', ProductAPIView.as_view(), name='producto-detalle'),

    # ViewSet: nueva práctica
    path("", include(router.urls)),
]

