from django.contrib.postgres import constraints
from django.db import models

# Create your models here.

class Product(models.Model):
    COLOR_CHOICES = [
        ('blanco', 'Blanco'),
        ('negro', 'Negro'),
        ('rojo', 'Rojo'),
        ('azul', 'Azul'),
        ('verde', 'Verde'),
        ('amarillo', 'Amarillo'),
        ('gris', 'Gris'),
        ('naranja', 'Naranja'),
        ('rosa', 'Rosa'),
        ('morado', 'Morado'),
        ('marron', 'Marrón'),
    ]
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, default='blanco')
    description = models.TextField()
    price = models.IntegerField(default=25000)
    quantity = models.IntegerField()
    views = models.IntegerField(default=0)
    sells = models.IntegerField(default=0)
    slug = models.SlugField(max_length=100, unique=True, null=False )
    def __str__(self):
        return self.title