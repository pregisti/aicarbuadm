from django.db import models
from django.utils import timezone
from cars.models import Car


class CarAlert(models.Model):
    """
    Alertas associados ao veículo (manutenção, recall, documentos, etc.)
    """
    ALERT_TYPES = [
        ("maintenance", "Manutenção"),
        ("document", "Documento"),
        ("recall", "Recall"),
        ("taxes", "Impostos"),
        ("other", "Outro"),
    ]

    SEVERITY_LEVELS = [
        ("info", "Informativo"),
        ("atencão", "Atenção"),
        ("critico", "Crítico"),
    ] 

    STATUS_CHOICES = [
        ("pendente", "Pendente"),
        ("resolvido", "Resolvido"),
        ("ignorado", "Ignorado"),
    ]

    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="alerts")
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    severity = models.CharField(max_length=20, choices=SEVERITY_LEVELS, default="info")
    message = models.CharField(max_length=255)
    due_date = models.DateField(blank=True, null=True)  # Ex: revisão até tal data
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.car} - {self.get_alert_type_display()} ({self.get_severity_display()})"
 