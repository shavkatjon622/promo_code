from django.db import models


class SiteSettings(models.Model):
    """Singleton — sayt bo'yicha global sozlamalar (admin paneldan)."""
    max_sliders = models.PositiveIntegerField(
        default=5,
        help_text="Bosh sahifadagi sliderда ko'rsatiladigan slaydlar soni (jami).",
    )

    class Meta:
        verbose_name = "Sayt sozlamasi"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return "Sayt sozlamalari"

    def save(self, *args, **kwargs):
        self.pk = 1  # har doim bitta qator
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
