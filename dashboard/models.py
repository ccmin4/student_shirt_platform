from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    designer = models.CharField(max_length=100)
    rating = models.FloatField(default=4.5)
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)