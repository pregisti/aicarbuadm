from rest_framework import serializers
from cars.models import Car


class CarSerializer(serializers.ModelSerializer):

    class Meta:
        model = Car
        fields = '__all__' 

#--------------------------------------------------------------#
# Usamos serializers principalmente quando trabalhamos com a 
# API do Django REST Framework (DRF). Eles servem para 
# converter objetos do Django (como modelos do banco de dados)
# em formatos como JSON e vice-versa
#---------------------------------------------------------------#        