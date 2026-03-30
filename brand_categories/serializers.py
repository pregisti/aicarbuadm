from rest_framework import serializers
from brand_categories.models import BrandCategorie


class BrandSerializer(serializers.ModelSerializer):

    class Meta:
        model = BrandCategorie
        fields = '__all__'  