from rest_framework import serializers
from . models import Partner
from categories.serializers import CategorySerializer


class PartnerSerializer(serializers.ModelSerializer):
    category = CategorySerializer()  # Aqui é o segredo

    class Meta:
        model = Partner
        fields = ['name', 'phone', 'e_mail', 'latitude', 'longitude', 'category']