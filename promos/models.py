from django.db import models
from django.utils import timezone
from categories.models import Category
from brands.models import Brand


class PromoCode(models.Model):
    title = models.CharField(max_length=255)
    code = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='promo_codes/', blank=True, null=True)
    url = models.URLField(max_length=255, blank=True, null=True)

    brand = models.ForeignKey(
        Brand, related_name='promo_codes', on_delete=models.PROTECT
    )
    category = models.ForeignKey(
        Category, related_name='promo_codes', on_delete=models.PROTECT
    )

    expires_at = models.DateTimeField(blank=True, null=True, db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category', 'is_active']),
            models.Index(fields=['brand', 'is_active']),
        ]

    def __str__(self):
        return f"{self.title} ({self.code})"

    @property
    def is_expired(self):
        return bool(self.expires_at and self.expires_at < timezone.now())

    @property
    def is_visible(self):
        """True if this promo should actually be shown to end users."""
        return self.is_active and not self.is_expired