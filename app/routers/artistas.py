
from fastapi import APIRouter, HTTPException, Depends
from app.crud import artistas as artista_crud
from app.schemas.artistas import ArtistaCreate, ArtistaUpdate, ArtistaPatch
from app.security import verificar_api_key

router = APIRouter(
    prefix="/artistas",
    tags=["Artistas"]
)


@router.get("/")
def listar_artistas():
    return artista_crud.listar_artistas()


@router.get("/{artista_id}/discografia")
def obtener_discografia_artista(artista_id: int):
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
def obtener_artista(artista_id: int):
    resultado = artista_crud.obtener_artista(artista_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return resultado[0]


@router.post("/", dependencies=[Depends(verificar_api_key)])
def crear_artista(artista: ArtistaCreate):
    resultado = artista_crud.crear_artista(
        artista.model_dump()
    )

    return resultado[0]


@router.put("/{artista_id}", dependencies=[Depends(verificar_api_key)])
def actualizar_artista(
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
def actualizar_parcial_artista(artista_id: int, artista: ArtistaPatch):
    datos = artista.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(
            status_code=422,
            detail="Debes enviar al menos un campo para actualizar"
        )

    resultado = artista_crud.actualizar_artista(artista_id, datos)

    if not resultado:
        raise HTTPException(status_code=404, detail="Artista no encontrado")

    return resultado[0]


@router.delete("/{artista_id}", dependencies=[Depends(verificar_api_key)])
def eliminar_artista(artista_id: int):
    resultado = artista_crud.eliminar_artista(artista_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Artista no encontrado"
        )

    return {
        "mensaje": "Artista eliminado correctamente"
    }
