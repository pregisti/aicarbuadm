from django.db import models

# Create your models here.

class Service(models.Model):
    
    name = models.CharField(max_length=300)
    hourly_rate = models.DecimalField(max_digits=20, decimal_places=2)
    hours = models.IntegerField(default=0)
    total_service = models.DecimalField(max_digits=20, decimal_places=2)
    description = models.TextField(null=True, blank=True)
    comments = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        self.total_service = self.hourly_rate * self.hours  # Calcula automaticamente
        super().save(*args, **kwargs) 