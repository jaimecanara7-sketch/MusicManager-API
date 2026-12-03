
import os
import secrets

from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verificar_api_key(api_key: str = Security(api_key_header)):
    clave_configurada = os.getenv("MUSICMANAGER_API_KEY")

    if not clave_configurada:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="La autenticación no está configurada"
        )

    if not api_key or not secrets.compare_digest(
        api_key,
        clave_configurada
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API Key incorrecta o no proporcionada"
        )

    return True
