from rest_framework.routers import DefaultRouter
from .views import BrandViewSet, BrandSliderViewSet

router = DefaultRouter()
router.register('sliders', BrandSliderViewSet, basename='brand-slider')
router.register('', BrandViewSet, basename='brand')

urlpatterns = router.urls