
from fastapi import APIRouter, HTTPException, Depends, Request

from app.crud import artistas as artista_crud
from app.schemas.artistas import ArtistaCreate, ArtistaUpdate, ArtistaPatch
from app.security import verificar_api_key
from app.limiter import limiter

router = APIRouter(
    prefix="/artistas",
    tags=["Artistas"]
)


@router.get("/")
@limiter.limit("100/minute")
def listar_artistas(request: Request):
    return artista_crud.listar_artistas()


@router.get("/{artista_id}/discografia")
@limiter.limit("100/minute")
def obtener_discografia_artista(request: Request, artista_id: int):
    resultado = artista_crud.obtener_discografia_artista(
        artista_id
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return resultado


@router.get("/{artista_id}")
@limiter.limit("100/minute")
def obtener_artista(request: Request, artista_id: int):
    resultado = artista_crud.obtener_artista(artista_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return resultado[0]


@router.post("/", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def crear_artista(request: Request, artista: ArtistaCreate):
    resultado = artista_crud.crear_artista(
        artista.model_dump()
    )

    return resultado[0]


@router.put("/{artista_id}", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def actualizar_artista(
    request: Request,
    artista_id: int,
    artista: ArtistaUpdate
):
    resultado = artista_crud.actualizar_artista(
        artista_id,
        artista.model_dump()
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return resultado[0]


@router.patch("/{artista_id}", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def actualizar_parcial_artista(
    request: Request,
    artista_id: int,
    artista: ArtistaPatch
):
    datos = artista.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(
            status_code=422,
            detail="Debes enviar al menos un campo para actualizar"
        )

    resultado = artista_crud.actualizar_artista(artista_id, datos)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return resultado[0]


@router.delete("/{artista_id}", dependencies=[Depends(verificar_api_key)])
@limiter.limit("100/minute")
def eliminar_artista(request: Request, artista_id: int):
    resultado = artista_crud.eliminar_artista(artista_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return {
        "mensaje": "Artista eliminado correctamente"
    }
