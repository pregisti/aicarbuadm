from rest_framework import serializers
from .models import InsuranceQuote


class VehicleSerializer(serializers.Serializer):
    plates = serializers.CharField()
    type = serializers.CharField()
    brand = serializers.CharField()
    model = serializers.CharField()
    year = serializers.IntegerField()
    market_value = serializers.FloatField()
    is_armored = serializers.BooleanField()
    is_adapted = serializers.BooleanField()

class OwnerSerializer(serializers.Serializer):
    name = serializers.CharField()
    cpf = serializers.CharField()
    age = serializers.IntegerField()
    gender = serializers.CharField()
    marital_status = serializers.CharField()
    zipcode = serializers.CharField()

class UsageSerializer(serializers.Serializer):
    type = serializers.CharField()
    estimated_km_per_year = serializers.IntegerField()
    garage_type = serializers.CharField()

class CoverageSerializer(serializers.Serializer):
    coverages = serializers.ListField(child=serializers.CharField())
    deductible_value = serializers.FloatField()
    assistances = serializers.ListField(child=serializers.CharField())

class HistorySerializer(serializers.Serializer):
    bonus_class = serializers.IntegerField()
    previous_claims = serializers.BooleanField()

class InsuranceQuoteRequestSerializer(serializers.Serializer):
    vehicle = VehicleSerializer()
    owner = OwnerSerializer()
    usage = UsageSerializer()
    coverage = CoverageSerializer()
    history = HistorySerializer()
