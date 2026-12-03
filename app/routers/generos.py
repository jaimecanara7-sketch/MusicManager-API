
from fastapi import APIRouter, HTTPException, Depends

from app.crud import generos as genero_crud
from app.schemas.generos import GeneroCreate, GeneroUpdate, GeneroPatch
from app.security import verificar_api_key


router = APIRouter(
    prefix="/generos",
    tags=["Géneros"]
)


# GET: consultas públicas

@router.get("/")
def listar_generos():
    return genero_crud.listar_generos()


@router.get("/{genero_id}")
def obtener_genero(genero_id: int):
    resultado = genero_crud.obtener_genero(genero_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return resultado[0]


# POST: crear género (requiere API Key)

@router.post("/", dependencies=[Depends(verificar_api_key)])
def crear_genero(genero: GeneroCreate):
    resultado = genero_crud.crear_genero(
        genero.model_dump()
    )

    return resultado[0]


# PUT: actualizar género completo (requiere API Key)

@router.put(
    "/{genero_id}",
    dependencies=[Depends(verificar_api_key)]
)
def actualizar_genero(
    genero_id: int,
    genero: GeneroUpdate
):
    resultado = genero_crud.actualizar_genero(
        genero_id,
        genero.model_dump()
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return resultado[0]


# PATCH: actualización parcial (requiere API Key)

@router.patch(
    "/{genero_id}",
    dependencies=[Depends(verificar_api_key)]
)
def actualizar_parcial_genero(
    genero_id: int,
    genero: GeneroPatch
):
    datos = genero.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(
            status_code=422,
            detail="Debes enviar al menos un campo para actualizar"
        )

    resultado = genero_crud.actualizar_genero(
        genero_id,
        datos
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return resultado[0]


# DELETE: eliminar género (requiere API Key)

@router.delete(
    "/{genero_id}",
    dependencies=[Depends(verificar_api_key)]
)
def eliminar_genero(genero_id: int):
    resultado = genero_crud.eliminar_genero(genero_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return {
        "mensaje": "Género eliminado correctamente"
    }
