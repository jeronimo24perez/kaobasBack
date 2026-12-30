from django.shortcuts import render
from rest_framework import generics, permissions

from products.models import Product
from products.serializer import ProductSerializer


# Create your views here.

class Products(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    lookup_field = 'slug'
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

