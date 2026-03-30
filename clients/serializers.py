from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import serializers
from django.contrib.auth.models import User
from clients.models import Client


# classe serializer padrão, usado para API REST padrão de listar, editar e deletar clientes
class ClientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Client
        fields = '__all__' 


# classe serializer específica para que o App mobile faça login no sistema
class EmailLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("E-mail ou senha inválidos.")

        user = authenticate(username=user.username, password=password)
        if user is None:
            raise serializers.ValidationError("E-mail ou senha inválidos.")

        refresh = RefreshToken.for_user(user)

        return {
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user_id': user.id,
            'email': user.email,
            'username': user.username,
        }

# classe serializer específica para ser usada em cadastros via APP mobile, ou pelo próprio cliente 
# ao efetuar cadastro via portal institucional
class ClientRegisterSerializer(serializers.Serializer):
    
    name = serializers.CharField(max_length=300)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, min_length=6)
    cpf_cnpj = serializers.CharField(max_length=50)
    celphone = serializers.CharField(max_length=50, allow_blank=True, required=False)
    zipcode = serializers.CharField(max_length=20, required=False)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Já existe um usuário com este e-mail.")
        return value

    def create(self, validated_data):
        # Cria usuário vinculado
        user = User.objects.create_user(
            username=validated_data["email"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        # Pega coordenadas pelo CEP, se disponível
        from localizations.utils import get_lat_lon_by_cep
        lat = lon = None
        if "zipcode" in validated_data and validated_data["zipcode"]:
            lat, lon = get_lat_lon_by_cep(validated_data["zipcode"])
            if lat:
                lat = float(str(lat).replace(',', '.'))
                lon = float(str(lon).replace(',', '.'))

        # Cria cliente
        client = Client.objects.create(
            user=user,
            name=validated_data["name"],
            email=validated_data["email"],
            cpf_cnpj=validated_data["cpf_cnpj"],
            celphone=validated_data.get("celphone"),
            zipcode=validated_data.get("zipcode"),
            latitude=lat,
            longitude=lon,
        )
        return client 
#--------------------------------------------------------------#
# Usamos serializers principalmente quando trabalhamos com a 
# API do Django REST Framework (DRF). Eles servem para 
# converter objetos do Django (como modelos do banco de dados)
# em formatos como JSON e vice-versa
#---------------------------------------------------------------#        