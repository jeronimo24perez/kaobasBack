from django.urls import path


from products.views import Products, ProductDetail

urlpatterns = [
    path('products/', Products.as_view(), name='blusa-list'),
    path('products/<slug:slug>/', ProductDetail.as_view(), name='blusa-detail'),
]
