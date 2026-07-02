from rest_framework import serializers
from .models import PromoCode
from categories.serializers import CategorySerializer
from brands.serializers import BrandSerializer


class PromoCodeListSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    image = serializers.SerializerMethodField()

    class Meta:
        model = PromoCode
        fields = ['id', 'title', 'image', 'brand', 'category', 'expires_at']

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class PromoCodeDetailSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    image = serializers.SerializerMethodField()

    class Meta:
        model = PromoCode
        fields = [
            'id', 'title', 'code', 'description', 'image', 'url',
            'brand', 'category', 'expires_at', 'created_at',
        ]

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class PromoCodeAdminSerializer(serializers.ModelSerializer):
    """Full read/write access for the admin panel — brand/category as raw IDs."""
    class Meta:
        model = PromoCode
        fields = [
            'id', 'title', 'code', 'description', 'image', 'url',
            'brand', 'category', 'expires_at', 'is_active',
            'created_at', 'updated_at',
        ]