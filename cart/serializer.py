from rest_framework import serializers

from cart.models import CartSession, CartItem
from products.models import Product
from products.serializer import ProductSerializer


class CartSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartSession
        fields = ('id', 'user')

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_slug = serializers.SlugRelatedField(
        slug_field='slug',
        queryset=Product.objects.all(),
        source='product',
        write_only=True
    )
    class Meta:
        model = CartItem
        fields = ('id', 'product', 'product_slug', 'session', 'quantity')
        read_only_fields = ['session']