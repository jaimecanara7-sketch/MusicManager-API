
from fastapi import APIRouter, HTTPException, Depends, Request

from app.crud import generos as genero_crud
from app.schemas.generos import GeneroCreate, GeneroUpdate, GeneroPatch
from app.security import verificar_api_key
from app.limiter import limiter


router = APIRouter(
    prefix="/generos",
    tags=["Géneros"]
)


# GET: consultas públicas

@router.get("/")
@limiter.limit("100/minute")
def listar_generos(request: Request):
    return genero_crud.listar_generos()


@router.get("/{genero_id}")
@limiter.limit("100/minute")
def obtener_genero(request: Request, genero_id: int):
    resultado = genero_crud.obtener_genero(genero_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return resultado[0]


# POST: crear género (requiere API Key)

@router.post("/", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def crear_genero(request: Request, genero: GeneroCreate):
    resultado = genero_crud.crear_genero(
        genero.model_dump()
    )

    return resultado[0]


# PUT: actualizar género completo (requiere API Key)

@router.put(
    "/{genero_id}",
    dependencies=[Depends(verificar_api_key)]
)
@limiter.limit("100/minute")
def actualizar_genero(
    request: Request,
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
@limiter.limit("100/minute")
def actualizar_parcial_genero(
    request: Request,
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
@limiter.limit("100/minute")
def eliminar_genero(request: Request, genero_id: int):
    resultado = genero_crud.eliminar_genero(genero_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Género no encontrado"
        )

    return {
        "mensaje": "Género eliminado correctamente"
    }
