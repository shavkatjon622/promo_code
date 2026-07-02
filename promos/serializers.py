from rest_framework import serializers
from .models import PromoCode
from categories.serializers import CategorySerializer
from brands.serializers import BrandSerializer


class PromoCodeListSerializer(serializers.ModelSerializer):
    """Lightweight - for the list view. Deliberately excludes `code`."""
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = PromoCode
        fields = [
            'id', 'title', 'image', 'brand', 'category', 'expires_at',
        ]


class PromoCodeDetailSerializer(serializers.ModelSerializer):
    """Full detail - includes the actual code, description, url."""
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = PromoCode
        fields = [
            'id', 'title', 'code', 'description', 'image', 'url',
            'brand', 'category', 'expires_at', 'created_at',
        ]


class PromoCodeAdminSerializer(serializers.ModelSerializer):
    """Full read/write access for the admin panel — brand/category as raw IDs."""
    class Meta:
        model = PromoCode
        fields = [
            'id', 'title', 'code', 'description', 'image', 'url',
            'brand', 'category', 'expires_at', 'is_active',
            'created_at', 'updated_at',
        ]