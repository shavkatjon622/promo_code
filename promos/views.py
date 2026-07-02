from django.db import models
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions, filters
from .models import PromoCode
from .serializers import (
    PromoCodeListSerializer,
    PromoCodeDetailSerializer,
    PromoCodeAdminSerializer,
)


# promos/views.py
class PromoCodeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PromoCode.objects.all()  # fallback for schema generation
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category', 'brand']
    search_fields = ['title', 'description']

    def get_queryset(self):
        return PromoCode.objects.select_related('brand', 'category').filter(
            is_active=True,
        ).filter(
            models.Q(expires_at__isnull=True) | models.Q(expires_at__gt=timezone.now())
        )

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return PromoCodeDetailSerializer
        return PromoCodeListSerializer