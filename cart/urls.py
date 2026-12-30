from django.urls import path
from .views import CartSessionView, CartItemView, CartItemDeleteView, CartItemUpdateView

urlpatterns = [
    path('session/', CartSessionView.as_view(), name='cart-session'),
    path('items/', CartItemView.as_view(), name='cart-items'),
    path('items/<slug:product_slug>/', CartItemDeleteView.as_view(), name='cart-item-delete'),
    path('items/update/<slug:product_slug>/', CartItemUpdateView.as_view(), name='cart-item-update'),
]
