from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets

from ecommerce.models import ProductModel
from .serializers import EcommerceProductSerializer

from .models import Product
from .serializers import ProductSerializer


class ProductAPIView(APIView):

    # GET: consultar todos los productos
    def get(self, request):
        productos = Product.objects.all()
        serializer = ProductSerializer(productos, many=True)
        return Response(serializer.data)

    # POST: crear un producto
    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # PUT: actualizar completamente un producto
    def put(self, request, pk):
        try:
            producto = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response(
                {"error": "Producto no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(producto, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # PATCH: actualizar parcialmente un producto
    def patch(self, request, pk):
        try:
            producto = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response(
                {"error": "Producto no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(
            producto,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: eliminar un producto
    def delete(self, request, pk):
        try:
            producto = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response(
                {"error": "Producto no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )

        producto.delete()

        return Response(
            {"mensaje": "Producto eliminado correctamente"},
            status=status.HTTP_204_NO_CONTENT
        )



class ProductViewSet(viewsets.ModelViewSet):
    queryset = ProductModel.objects.all()
    serializer_class = EcommerceProductSerializer