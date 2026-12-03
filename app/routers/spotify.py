
"""Endpoints para consultar el catálogo de Spotify."""

from fastapi import APIRouter, HTTPException, Query, Request
import requests

from app.spotify import buscar_en_spotify
from app.limiter import limiter


router = APIRouter(
    prefix="/spotify",
    tags=["Spotify"]
)


@router.get("/buscar", summary="Buscar en Spotify")
@limiter.limit("100/minute")
def buscar_spotify(
    request: Request,
    consulta: str = Query(..., min_length=1),
    tipo: str = Query("artist"),
    limite: int = Query(10, ge=1, le=10)
):
    """Busca artistas, álbumes o canciones en Spotify."""

    if tipo not in ["artist", "album", "track"]:
        raise HTTPException(
            status_code=400,
            detail="El tipo debe ser artist, album o track"
        )

    try:
        resultados = buscar_en_spotify(consulta, tipo, limite)

        clave = {
            "artist": "artists",
            "album": "albums",
            "track": "tracks"
        }[tipo]

        elementos = resultados[clave]["items"]

        return {
            "total": resultados[clave]["total"],
            "resultados": [
                {
                    "nombre": elemento.get("name"),
                    "spotify_id": elemento.get("id"),
                    "tipo": elemento.get("type"),
                    "spotify_url": elemento.get(
                        "external_urls", {}
                    ).get("spotify")
                }
                for elemento in elementos
            ]
        }

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="No se ha podido conectar con Spotify"
        )
