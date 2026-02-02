from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','title']
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields=[
            'id',
            'owner',
            'category',
            'title',
            'description',
            'price',
            'in_stock',
            'created_at',
        ]