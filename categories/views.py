from rest_framework import viewsets, permissions
from .models import Category
from .serializers import CategorySerializer


# categories/views.py
class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer