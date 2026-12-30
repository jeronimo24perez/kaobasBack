from django.db import models

from users.models import CustomUser
from products.models import Product


# Create your models here.

class CartSession(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, unique=True, blank=False, null=False)

class CartItem(models.Model):
    id = models.AutoField(primary_key=True)
    session = models.ForeignKey(CartSession, on_delete=models.CASCADE, unique=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, unique=False)
    quantity = models.IntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["session", "product"], name="unique_product_session"),
        ]