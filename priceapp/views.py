from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.http import HttpResponse
from django.views import View

from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer
from .filters import ProductFilter

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
        DjangoFilterBackend,
    ]
    search_fields = ['title', 'description']
    filterset_class = ProductFilter
    ordering = ['-created_at']

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ['title']  
    ordering_fields = ['id', 'title']  
    ordering = ['id']  
class Home(View):
    def get(self, request):
        return HttpResponse("Welcome to shop!")