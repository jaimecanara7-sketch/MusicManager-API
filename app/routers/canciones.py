
from fastapi import APIRouter, HTTPException, Depends

from app.crud import canciones as cancion_crud
from app.schemas.canciones import CancionCreate, CancionUpdate, CancionPatch
from app.security import verificar_api_key


router = APIRouter(
    prefix="/canciones",
    tags=["Canciones"]
)


# GET: consultas públicas

@router.get("/")
def listar_canciones():
    return cancion_crud.listar_canciones()


@router.get("/{cancion_id}")
def obtener_cancion(cancion_id: int):
    resultado = cancion_crud.obtener_cancion(cancion_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return resultado[0]


# POST: crear canción (requiere API Key)

@router.post("/", dependencies=[Depends(verificar_api_key)])
def crear_cancion(cancion: CancionCreate):
    resultado = cancion_crud.crear_cancion(
        cancion.model_dump()
    )

    return resultado[0]


# PUT: actualizar canción completa (requiere API Key)

@router.put(
    "/{cancion_id}",
    dependencies=[Depends(verificar_api_key)]
)
def actualizar_cancion(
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
def actualizar_parcial_cancion(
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
def eliminar_cancion(cancion_id: int):
    resultado = cancion_crud.eliminar_cancion(cancion_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción no encontrada"
        )

    return {
        "mensaje": "Canción eliminada correctamente"
    }
