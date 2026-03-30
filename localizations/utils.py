import requests


def get_lat_lon_by_cep(cep):
    """Busca latitude e longitude pelo CEP usando a API Nominatim (OpenStreetMap)."""
    url = f"https://nominatim.openstreetmap.org/search?format=json&q={cep},Brasil"
    
    try:
        response = requests.get(url, headers={'User-Agent': 'DjangoApp'})
        response.raise_for_status()  # Lança erro se houver problema na requisição

        data = response.json()
        if data:
            return float(data[0]['lat']), float(data[0]['lon'])
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição da API: {e}")  # Log para depuração

    return None, None