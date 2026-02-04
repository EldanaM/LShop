from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ProductViewSet, Home

router = DefaultRouter()
router.register("products",ProductViewSet,basename="products")
# 127.... /products/
urlpatterns = [
    path('', include(router.urls)),
    path('home/',Home.as_view()),
]