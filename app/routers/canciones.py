
from fastapi import APIRouter, HTTPException, Depends, Request

from app.crud import canciones as cancion_crud
from app.schemas.canciones import CancionCreate, CancionUpdate, CancionPatch
from app.security import verificar_api_key
from app.limiter import limiter


router = APIRouter(
    prefix="/canciones",
    tags=["Canciones"]
)


# GET: consultas públicas

@router.get("/")
@limiter.limit("100/minute")
def listar_canciones(request: Request):
    return cancion_crud.listar_canciones()


@router.get("/{cancion_id}")
@limiter.limit("100/minute")
def obtener_cancion(request: Request, cancion_id: int):
    resultado = cancion_crud.obtener_cancion(cancion_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return resultado[0]


# POST: crear canción (requiere API Key)

@router.post("/", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def crear_cancion(request: Request, cancion: CancionCreate):
    resultado = cancion_crud.crear_cancion(
        cancion.model_dump()
    )

    return resultado[0]


# PUT: actualizar canción completa (requiere API Key)

@router.put(
    "/{cancion_id}",
    dependencies=[Depends(verificar_api_key)]
)
@limiter.limit("100/minute")
def actualizar_cancion(
    request: Request,
    cancion_id: int,
    cancion: CancionUpdate
):
    resultado = cancion_crud.actualizar_cancion(
        cancion_id,
        cancion.model_dump()
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return resultado[0]


# PATCH: actualización parcial (requiere API Key)

@router.patch(
    "/{cancion_id}",
    dependencies=[Depends(verificar_api_key)]
)
@limiter.limit("100/minute")
def actualizar_parcial_cancion(
    request: Request,
    cancion_id: int,
    cancion: CancionPatch
):
    datos = cancion.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(
            status_code=422,
            detail="Debes enviar al menos un campo para actualizar"
        )

    resultado = cancion_crud.actualizar_cancion(
        cancion_id,
        datos
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return resultado[0]


# DELETE: eliminar canción (requiere API Key)

@router.delete(
    "/{cancion_id}",
    dependencies=[Depends(verificar_api_key)]
)
@limiter.limit("100/minute")
def eliminar_cancion(request: Request, cancion_id: int):
    resultado = cancion_crud.eliminar_cancion(cancion_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return {
        "mensaje": "Canción eliminada correctamente"
    }
