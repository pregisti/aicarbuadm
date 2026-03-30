from rest_framework import serializers
from .models import Dashboard
from cars.models import Car
from budgets.models import Budget
from car_alerts.models import CarAlert
from mileages.models import MileageHistory


class DashboardSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()
    car = serializers.SerializerMethodField()
    last_budget = serializers.SerializerMethodField()
    last_alert = serializers.SerializerMethodField()
    last_mileage = serializers.SerializerMethodField()
    total_budgets = serializers.SerializerMethodField()
    total_alerts = serializers.SerializerMethodField()
    total_mileage = serializers.SerializerMethodField()
    next_maintenance_date = serializers.SerializerMethodField()
    next_mileage_alert = serializers.SerializerMethodField()

    class Meta:
        model = Dashboard
        fields = [
            "id",
            "user",
            "car",
            "last_budget",
            "last_alert",
            "last_mileage",
            "total_budgets",
            "total_alerts",
            "total_mileage",
            "next_maintenance_date",
            "next_mileage_alert",
        ]

    # --- Dono do carro (Client ligado ao Car) ---
    def get_user(self, obj):
        car = obj.car
        if car and car.client and car.client.user:
            return {"name": car.client.user.first_name}
        return None

    # --- Dados do carro ---
    def get_car(self, obj):
        car = obj.car
        if not car:
            return None
        return {
            "plate": car.plates,
            "brand": car.brand.name if car.brand else None,
            "model": car.model,
            "year": car.year_model,
        }

    # --- Último orçamento (Budget via plates) ---
    def get_last_budget(self, obj):
        if not obj.car or not obj.car.plates:
            return None
        budget = Budget.objects.filter(plates=obj.car.plates).order_by("-created_at").first()
        if budget:
            return {
                "id": budget.id,
                "number_os": budget.number_os,
                "status": budget.status,
                "total_os": str(budget.total_os),
                "date": budget.created_at,
            }
        return None

    # --- Último alerta (CarAlert via car.plates) ---
    def get_last_alert(self, obj):
        if not obj.car or not obj.car.plates:
            return None
        alert = CarAlert.objects.filter(car__plates=obj.car.plates).order_by("-created_at").first()
        if alert:
            return {
                "id": alert.id,
                "message": alert.message,  # menssagem do alerta
                "date": alert.created_at,
            }
        return None

    # --- Última quilometragem (MileageHistory via car.plates) ---
    def get_last_mileage(self, obj):
        if not obj.car or not obj.car.plates:
            return None
        mileage = MileageHistory.objects.filter(car__plates=obj.car.plates).order_by("-created_at").first()
        if mileage:
            return {
                "id": mileage.id,
                "mileage": mileage.mileage,  # quilometragem
                "date": mileage.created_at,
            }
        return None

    # --- Totais ---
    def get_total_budgets(self, obj):
        if not obj.car or not obj.car.plates:
            return 0
        return Budget.objects.filter(plates=obj.car.plates).count()

    def get_total_alerts(self, obj):
        if not obj.car or not obj.car.plates:
            return 0
        return CarAlert.objects.filter(car__plates=obj.car.plates).count()

    def get_total_mileage(self, obj):
        if not obj.car or not obj.car.plates:
            return 0
        mileage = MileageHistory.objects.filter(car__plates=obj.car.plates).order_by("-created_at").first()
        return mileage.mileage if mileage else 0

    # --- Próximas manutenções / alertas ---
    def get_next_maintenance_date(self, obj):
        return obj.next_maintenance_date

    def get_next_mileage_alert(self, obj):
        return obj.next_mileage_alert
