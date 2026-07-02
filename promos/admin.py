from django.contrib import admin
from .models import PromoCode


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'title', 'code', 'brand', 'category',
        'is_active', 'expires_at', 'created_at',
    )
    list_filter = ('is_active', 'category', 'brand')
    search_fields = ('title', 'code')
    autocomplete_fields = ('brand', 'category')
    list_editable = ('is_active',)