
from django.db import models

class ElectricityData(models.Model):
    timestamp = models.DateTimeField(unique=True)
    price = models.FloatField(help_text="Price in cents/kWh")
    load = models.IntegerField(help_text="Load in MW")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = "Electricity Data"

    def __str__(self):
        return f"{self.timestamp.strftime('%Y-%m-%d %H:%M')}: {self.price} c/kWh, {self.load} MW"
