
from fastapi import APIRouter, Depends

from app.security import verificar_api_key

router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)


@router.get("/verify", summary="Verificar API Key")
def verificar_sesion(
    autenticado: bool = Depends(verificar_api_key)
):
    return {
        "autenticado": autenticado,
        "mensaje": "Autenticación correcta"
    }
