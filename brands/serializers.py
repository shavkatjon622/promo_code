from rest_framework import serializers
from .models import Brand, BrandSlider


class BrandSliderSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrandSlider
        fields = ['id', 'brand', 'image', 'position']


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name', 'image', 'created_at']


class BrandDetailSerializer(BrandSerializer):
    """Used when you want a brand + its sliders in one response."""
    sliders = BrandSliderSerializer(many=True, read_only=True)

    class Meta(BrandSerializer.Meta):
        fields = BrandSerializer.Meta.fields + ['sliders']