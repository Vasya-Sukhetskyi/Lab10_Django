from django.db import models

class Locomotive(models.Model):
    loco_id = models.CharField(max_length=20, primary_key=True, verbose_name="ID Локомотива")
    depo = models.CharField(max_length=100, verbose_name="Депо")
    loco_type = models.CharField(max_length=50, verbose_name="Тип")
    year = models.IntegerField(verbose_name="Рік випуску")

    def __str__(self):
        return f"{self.loco_id} ({self.depo})"

    class Meta:
        verbose_name = "Локомотив"
        verbose_name_plural = "Локомотиви"
