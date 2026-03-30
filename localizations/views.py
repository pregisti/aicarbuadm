from django.shortcuts import render
from .utils import get_lat_lon_by_cep


def findByCep(request):
    lat, lon = None, None
    
    if request.method == 'POST':
        cep = request.POST.get('cep')
        coords = get_lat_lon_by_cep(cep)

        if coords:
            lat = coords['lat']
            lon = coords['lon']

    return render(request, 'localizacao/mapa.html', {'lat': lat, 'lon': lon})