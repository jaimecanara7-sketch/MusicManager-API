"""Conexión con Spotify Web API."""

import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()


SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")


def obtener_token():
    """Obtiene un token de acceso de Spotify."""

    respuesta = requests.post(
        "https://accounts.spotify.com/api/token",
        auth=HTTPBasicAuth(
            SPOTIFY_CLIENT_ID,
            SPOTIFY_CLIENT_SECRET
        ),
        data={
            "grant_type": "client_credentials"
        },
        timeout=15
    )

    respuesta.raise_for_status()

    return respuesta.json()["access_token"]
def buscar_en_spotify(consulta: str, tipo: str, limite: int = 10):
    """Busca artistas, álbumes o canciones en Spotify."""

    token = obtener_token()

    respuesta = requests.get(
        "https://api.spotify.com/v1/search",
        headers={
            "Authorization": f"Bearer {token}"
        },
        params={
            "q": consulta,
            "type": tipo,
            "limit": limite,
            "market": "ES"
        },
        timeout=15
    )

    respuesta.raise_for_status()

    return respuesta.json()