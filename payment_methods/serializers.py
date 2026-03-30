from rest_framework import serializers
from . models import PayMent_Method

class Payment_MethodSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = PayMent_Method
        fields = '__all__'