# utils/jwt_auth.py
import requests
from django.conf import settings

def get_jwt_access_token():
    auth_url = settings.CARBU_AUTH_URL
    credentials = {
        "username": settings.PORTAL_USERNAME,
        "password": settings.PORTAL_PASSWORD,
    }
    try:
        response = requests.post(auth_url, json=credentials)
        response.raise_for_status()
        access_token = response.json().get("access")
        if not access_token:
            raise Exception("Token de acesso não encontrado na resposta.")
        return access_token
    except requests.exceptions.RequestException as e:
        print(f"[Portal JWT] Erro ao obter token: {e}")
        return None
 