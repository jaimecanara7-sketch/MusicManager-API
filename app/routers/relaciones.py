
from fastapi import APIRouter, HTTPException, Depends

from app.crud import relaciones as relaciones_crud
from app.schemas.relaciones import (
    ArtistaAlbumCreate,
    ArtistaCancionCreate
)
from app.security import verificar_api_key


router = APIRouter(
    prefix="/relaciones",
    tags=["Relaciones"]
)


# ARTISTAS - ÁLBUMES

# GET: consulta pública

@router.get("/artistas/{artista_id}/albumes")
def listar_albumes_artista(artista_id: int):
    return relaciones_crud.listar_albumes_artista(artista_id)


@router.get("/albumes/{album_id}/artistas")
def listar_artistas_album(album_id: int):
    return relaciones_crud.listar_artistas_album(album_id)


# POST: asociar artista y álbum (requiere API Key)

@router.post(
    "/artistas-albumes",
    dependencies=[Depends(verificar_api_key)]
)
def asociar_artista_album(datos: ArtistaAlbumCreate):
    resultado = relaciones_crud.asociar_artista_album(
        datos.artista_id,
        datos.album_id
    )

    return resultado[0]


# DELETE: eliminar relación (requiere API Key)

@router.delete(
    "/artistas/{artista_id}/albumes/{album_id}",
    dependencies=[Depends(verificar_api_key)]
)
def eliminar_artista_album(artista_id: int, album_id: int):
    resultado = relaciones_crud.eliminar_artista_album(
        artista_id,
        album_id
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Relación no encontrada"
        )

    return {
        "mensaje": "Relación artista-álbum eliminada"
    }


# ARTISTAS - CANCIONES

# GET: consultas públicas

@router.get("/artistas/{artista_id}/canciones")
def listar_canciones_artista(artista_id: int):
    return relaciones_crud.listar_canciones_artista(artista_id)


@router.get("/canciones/{cancion_id}/artistas")
def listar_artistas_cancion(cancion_id: int):
    return relaciones_crud.listar_artistas_cancion(cancion_id)


@router.get("/canciones/{cancion_id}/genero")
def obtener_genero_cancion(cancion_id: int):
    resultado = relaciones_crud.obtener_genero_cancion(cancion_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Canción o género no encontrado"
        )

    return resultado


# POST: asociar artista y canción (requiere API Key)

@router.post(
    "/artistas-canciones",
    dependencies=[Depends(verificar_api_key)]
)
def asociar_artista_cancion(datos: ArtistaCancionCreate):
    resultado = relaciones_crud.asociar_artista_cancion(
        datos.artista_id,
        datos.cancion_id
    )

    return resultado[0]


# DELETE: eliminar relación (requiere API Key)

@router.delete(
    "/artistas/{artista_id}/canciones/{cancion_id}",
    dependencies=[Depends(verificar_api_key)]
)
def eliminar_artista_cancion(
    artista_id: int,
    cancion_id: int
):
    resultado = relaciones_crud.eliminar_artista_cancion(
        artista_id,
        cancion_id
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Relación no encontrada"
        )

    return {
        "mensaje": "Relación artista-canción eliminada"
    }
