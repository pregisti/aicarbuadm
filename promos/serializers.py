from rest_framework import serializers
from .models import PromoCampaign

class PromoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PromoCampaign
        fields = '__all__'

    def create(self, validated_data):
        services = validated_data.pop('applicable_services', [])
        products = validated_data.pop('applicable_products', [])

        instance = PromoCampaign.objects.create(**validated_data)

        # Grava os campos JSONField após criar a instância
        instance.applicable_services = services
        instance.applicable_products = products
        instance.save()

        print("✅ JSONField salvo:")
        print(" - applicable_services:", instance.applicable_services)
        print(" - applicable_products:", instance.applicable_products)

        return instance

    def update(self, instance, validated_data):
        services = validated_data.pop('applicable_services', None)
        products = validated_data.pop('applicable_products', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if services is not None:
            instance.applicable_services = services
        if products is not None:
            instance.applicable_products = products

        instance.save()

        return instance

#--------------------------------------------------------------#
# Usamos serializers principalmente quando trabalhamos com a 
# API do Django REST Framework (DRF). Eles servem para 
# converter objetos do Django (como modelos do banco de dados)
# em formatos como JSON e vice-versa
#---------------------------------------------------------------#     