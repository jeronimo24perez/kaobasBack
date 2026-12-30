from django.shortcuts import render
from rest_framework import generics, permissions, serializers

from cart.models import CartItem, CartSession
from cart.serializer import CartItemSerializer, CartSessionSerializer


# Create your views here.

class CartSessionView(generics.ListCreateAPIView):
    queryset = CartSession.objects.all()
    serializer_class = CartSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CartBaseView:
    permission_classes = [permissions.IsAuthenticated]

    def get_session(self):
        user = self.request.user
        if not user.is_authenticated:
            return None
        session, _ = CartSession.objects.get_or_create(user=user)
        return session

class CartItemView(CartBaseView, generics.ListCreateAPIView):
    serializer_class = CartItemSerializer

    def get_queryset(self):
        session = self.get_session()
        if not session:
            return CartItem.objects.none()
        return CartItem.objects.filter(session=session)

    def perform_create(self, serializer):
        session = self.get_session()
        if not session:
            raise serializers.ValidationError('Session does not exist')
        serializer.save(session=session)

class CartItemDeleteView(CartBaseView, generics.DestroyAPIView):
    serializer_class = CartItemSerializer

    def get_object(self):
        product_slug = self.kwargs['product_slug']
        return generics.get_object_or_404(CartItem, session=self.get_session(), product__slug=product_slug)

class CartItemUpdateView(CartBaseView, generics.UpdateAPIView):
    serializer_class = CartItemSerializer

    def get_object(self):
        product_slug = self.kwargs['product_slug']
        return generics.get_object_or_404(CartItem, session=self.get_session(), product__slug=product_slug)


    
