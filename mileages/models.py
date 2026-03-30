from django.db import models
from django.utils import timezone
from cars.models import Car


class MileageHistory(models.Model):
    """
    Histórico de quilometragem do veículo
    """
    SOURCE_CHOICES = [
        ("user", "Usuário"),
        ("workshop", "Oficina"),
        ("system", "Sistema/API"),
    ]

    car = models.ForeignKey(
        Car, on_delete=models.CASCADE, related_name="mileage_history"
    )
    mileage = models.PositiveIntegerField()  # km rodados
    date = models.DateField(default=timezone.now)
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default="user")
    created_at = models.DateTimeField(auto_now_add=True)  # <-- mantemos só este

    def __str__(self):
        return f"{self.car} - {self.mileage} km ({self.date})"
