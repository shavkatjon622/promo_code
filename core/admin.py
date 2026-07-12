from django.contrib import admin
from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("__str__", "max_sliders")

    def has_add_permission(self, request):
        # Faqat bitta sozlama qatori bo'lsin
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
