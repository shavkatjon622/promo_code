from rest_framework import viewsets
from .models import Brand, BrandSlider
from .serializers import BrandSerializer, BrandDetailSerializer, BrandSliderSerializer


class BrandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brand.objects.all()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return BrandDetailSerializer
        return BrandSerializer


class BrandSliderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BrandSlider.objects.all()
    serializer_class = BrandSliderSerializer