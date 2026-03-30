# geoapi/views.py

from rest_framework.decorators import api_view, permission_classes #Decoradores do Django REST Framework que definem o tipo da requisição (GET, POST...) e quem pode acessar (aqui, só autenticados). 
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from math import radians, sin, cos, sqrt, atan2 # Biblioteca para cálculos matemáticos (usada para calcular a distância entre dois pontos geográficos).
from partners.models import Partner
from partners.serializers import PartnerSerializer #Serializador que transforma o objeto Python em JSON.



#Converte as coordenadas para radianos (medida angular).
#Usa a fórmula de Haversine para calcular a distância entre dois pontos na Terra.
#Retorna a distância em quilômetros.
def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

#só aceita requisições GET, e somente usuários autenticados podem acesar
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def partners_proximos(request):
#coleta e valida os parâmetros da URL, converte coordenadas para float para usar nos cálculos
    try: 
        lat = float(request.GET.get("latitude"))
        lon = float(request.GET.get("longitude"))
        raio_km = float(request.GET.get("raio", 10))
        categoria = request.GET.get("categoria")
    except (TypeError, ValueError):
        return Response({"erro": "Parâmetros inválidos."}, status=400)

    #filtra parceiros válidos, ignoras quem não tiver localização cadastrada
    partners = Partner.objects.exclude(latitude__isnull=True, longitude__isnull=True)
    #filtra por categoria recebida na chamada
    if categoria:
        partners = partners.filter(category__name__icontains=categoria)

#calcula distância das coordenadas recebidas para cada um dos parceiros encontrados, monta a lista de resposta
    resultado = []
    for partner in partners:
        distancia = haversine(lat, lon, partner.latitude, partner.longitude)
        if distancia <= raio_km:
            # Serializa individualmente o partner
            partner_data = PartnerSerializer(partner).data
            partner_data["distancia_km"] = round(distancia, 2)  # <-- adiciona a distância aqui
            resultado.append(partner_data)

    return Response({"partners": resultado})

