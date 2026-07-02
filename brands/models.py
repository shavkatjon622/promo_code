from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='brands/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class BrandSlider(models.Model):
    brand = models.ForeignKey(
        Brand, related_name='sliders', on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to='brand_sliders/')
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"Slider #{self.id} - {self.brand.name}"