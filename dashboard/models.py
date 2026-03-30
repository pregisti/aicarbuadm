# ===============================
# app: dashboard/models.py
# ===============================

# Importações necessárias do Django e de apps relacionados
from django.db import models
from cars.models import Car                 # modelo de carro (referência principal)
from budgets.models import Budget           # modelo de orçamento/manutenção (chamado de budgets)
from car_alerts.models import CarAlert      # modelo de alertas do carro
from mileages.models import MileageHistory  # histórico de quilometragens


# ===============================
# Modelo principal: Dashboard
# ===============================
class Dashboard(models.Model): 
    # -------------------------------
    # Relação com o carro
    # -------------------------------
    # Um carro tem um único dashboard (OneToOne).
    # Se o carro for excluído, o dashboard também será removido (CASCADE).
    car = models.OneToOneField(
        Car,
        on_delete=models.CASCADE,
        related_name="dashboard"
    )

    # -------------------------------
    # Últimos registros relacionados
    # -------------------------------
    # Último orçamento (manutenção) feito
    last_budget = models.ForeignKey(
        Budget,
        on_delete=models.SET_NULL,       # se o orçamento for apagado, o campo vira NULL
        null=True,
        blank=True,
        related_name="dashboards"
    )

    # Último alerta do carro
    last_alert = models.ForeignKey(
        CarAlert,
        on_delete=models.SET_NULL,       # se o alerta for apagado, o campo vira NULL
        null=True,
        blank=True,
        related_name="dashboards"
    )

    # Última quilometragem registrada
    last_mileage = models.ForeignKey(
        MileageHistory,
        on_delete=models.SET_NULL,       # se a quilometragem for apagada, o campo vira NULL
        null=True,
        blank=True,
        related_name="dashboards"
    )

    # -------------------------------
    # Campos agregados (totais)
    # -------------------------------
    total_budgets = models.PositiveIntegerField(
        default=0
    )  # total de manutenções feitas no carro

    total_alerts = models.PositiveIntegerField(
        default=0
    )  # total de alertas já gerados

    total_mileage = models.PositiveIntegerField(
        default=0
    )  # km acumulado (ou último registrado)

    # -------------------------------
    # Informações úteis para mobile
    # -------------------------------
    next_maintenance_date = models.DateField(
        null=True,
        blank=True
    )  # próxima data de revisão recomendada

    next_mileage_alert = models.PositiveIntegerField(
        null=True,
        blank=True
    )  # km alvo para próxima revisão

    # -------------------------------
    # Controle de atualização
    # -------------------------------
    updated_at = models.DateTimeField(
        auto_now=True
    )  # atualizado automaticamente a cada alteração

    # -------------------------------
    # Representação em string
    # -------------------------------
    #def __str__(self):
        # Car campo plates (placa do carro)
    #    return f"Dashboard - {self.car.plates}"
    def __str__(self):
        budget = getattr(self.car, "budget", None)  # tenta pegar o budget ligado ao carro
        if budget and budget.plates:
            return f"Dashboard - {budget.plates}"
        return "Dashboard - Sem placa"
