from django.contrib import admin
from .models import Brand, BrandSlider


class BrandSliderInline(admin.TabularInline):
    model = BrandSlider
    extra = 1


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)
    inlines = [BrandSliderInline]


@admin.register(BrandSlider)
class BrandSliderAdmin(admin.ModelAdmin):
    list_display = ('id', 'brand', 'position')
    list_filter = ('brand',)