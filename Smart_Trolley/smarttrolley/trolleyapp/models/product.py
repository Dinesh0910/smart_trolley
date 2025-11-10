from django.db import models
from .aisle import Aisle

class Product(models.Model):
    aisle = models.ForeignKey(Aisle, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.FloatField()
    discount = models.FloatField(default=0)
    stock = models.IntegerField(default=0)
    code = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name
