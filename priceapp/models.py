from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    title = models.CharField(max_length=100)
    def __str__(self):
        return self.title

class Product(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE,
                              related_name="products")
    category = models.ForeignKey(Category,on_delete=models.PROTECT,
                                 related_name="category_products")

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    price = models.DecimalField(max_digits=12,decimal_places=2)
    in_stock = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title