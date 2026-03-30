# ===============================
# dashboard/signals.py
# ===============================

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from budgets.models import Budget
from car_alerts.models import CarAlert
from mileages.models import MileageHistory
from cars.models import Car  # precisamos importar Car
from .models import Dashboard


# ===============================
# Função principal de atualização
# ===============================
def update_dashboard(car):
    """
    Atualiza ou cria o Dashboard do carro.
    """
    # Cria ou recupera o dashboard do carro
    dashboard, created = Dashboard.objects.get_or_create(car=car)

    # -------------------------------
    # Últimos registros
    # -------------------------------
    last_budget = Budget.objects.filter(plates=car.plates).order_by("-created_at").first()
    last_alert = CarAlert.objects.filter(car=car).order_by("-created_at").first()
    last_mileage = MileageHistory.objects.filter(car=car).order_by("-created_at").first()

    dashboard.last_budget = last_budget
    dashboard.last_alert = last_alert
    dashboard.last_mileage = last_mileage

    # -------------------------------
    # Totais
    # -------------------------------
    dashboard.total_budgets = Budget.objects.filter(plates=car.plates).count()
    dashboard.total_alerts = CarAlert.objects.filter(car=car).count()
    dashboard.total_mileage = last_mileage.mileage if last_mileage else 0

    # -------------------------------
    # Próximos eventos
    # -------------------------------
    dashboard.next_maintenance_date = (
        last_budget.next_maintenance_date
        if last_budget and hasattr(last_budget, "next_maintenance_date")
        else None
    )
    dashboard.next_mileage_alert = (
        last_mileage.mileage + 10000 if last_mileage else None
    )

    # -------------------------------
    # Salvar alterações
    # -------------------------------
    dashboard.save()


# ===============================
# Função auxiliar para resolver car a partir de plate
# ===============================
def get_car_from_budget(instance):
    """
    Tenta buscar o objeto Car correspondente ao plate do Budget.
    Se não encontrar, retorna None.
    """
    if instance.plates:
        try:
            return Car.objects.get(plates=instance.plates)
        except Car.DoesNotExist:
            return None
    return None


# ===============================
# Signals para Budget
# ===============================
@receiver(post_save, sender=Budget)
def budget_saved(sender, instance, **kwargs):
    car = get_car_from_budget(instance)
    if car:
        update_dashboard(car)


@receiver(post_delete, sender=Budget)
def budget_deleted(sender, instance, **kwargs):
    car = get_car_from_budget(instance)
    if car:
        update_dashboard(car)


# ===============================
# Signals para CarAlert
# ===============================
@receiver(post_save, sender=CarAlert)
def caralert_saved(sender, instance, **kwargs):
    update_dashboard(instance.car)


@receiver(post_delete, sender=CarAlert)
def caralert_deleted(sender, instance, **kwargs):
    update_dashboard(instance.car)


# ===============================
# Signals para MileageHistory
# ===============================
@receiver(post_save, sender=MileageHistory)
def mileage_saved(sender, instance, **kwargs):
    update_dashboard(instance.car)


@receiver(post_delete, sender=MileageHistory)
def mileage_deleted(sender, instance, **kwargs):
    update_dashboard(instance.car)
