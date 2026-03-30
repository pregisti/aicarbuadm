from rest_framework import serializers
from .models import CarAlert
from cars.models import Car


class AlertSerializer(serializers.ModelSerializer):
    plates = serializers.CharField(write_only=True)  # entrada
    car_plates = serializers.CharField(source="car.plates", read_only=True)  # saída

    class Meta:
        model = CarAlert
        fields = [
            'id',
            'title',
            'description',
            'status',
            'created_at',
            'updated_at',
            'car',
            'plates',
            'car_plates',
        ]
        extra_kwargs = {
            'car': {'write_only': True, 'required': False}
        }

    def create(self, validated_data):
        plates = validated_data.pop("plates", None)
        if plates:
            try:
                car = Car.objects.get(plates=plates)
            except Car.DoesNotExist:
                raise serializers.ValidationError({"plates": "Carro não encontrado com esta placa"})
            validated_data["car"] = car
        return super().create(validated_data)

    def update(self, instance, validated_data):
        plates = validated_data.pop("plates", None)
        if plates:
            try:
                car = Car.objects.get(plates=plates)
            except Car.DoesNotExist:
                raise serializers.ValidationError({"plates": "Carro não encontrado com esta placa"})
            validated_data["car"] = car
        return super().update(instance, validated_data)
