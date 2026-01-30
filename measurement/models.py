from django.db import models


class Sensor(models.Model):
    """Модель датчика. Содержит название и описание (опционально)."""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Measurement(models.Model):
    """
    Модель измерения температуры.
    Связана с датчиком через ForeignKey.
    Время создания проставляется автоматически (auto_now_add).
    Изображение опционально (null=True, blank=True).
    """
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='measurements')
    temperature = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)    # Автоматическое время создания
    image = models.ImageField(upload_to='measurements/', null=True, blank=True) # Опциональное изображение
