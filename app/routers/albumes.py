
from fastapi import APIRouter, HTTPException, Depends

from app.crud import albumes as album_crud
from app.schemas.albumes import AlbumCreate, AlbumUpdate, AlbumPatch
from app.security import verificar_api_key


router = APIRouter(
    prefix="/albumes",
    tags=["Álbumes"]
)


# GET: consultas públicas

@router.get("/")
def listar_albumes():
    return album_crud.listar_albumes()


@router.get("/{album_id}")
def obtener_album(album_id: int):
    resultado = album_crud.obtener_album(album_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Álbum no encontrado"
        )

    return resultado[0]


# POST: crear álbum (requiere API Key)

@router.post("/", dependencies=[Depends(verificar_api_key)])
def crear_album(album: AlbumCreate):
    resultado = album_crud.crear_album(
        album.model_dump()
    )

    return resultado[0]


# PUT: actualizar álbum completo (requiere API Key)

@router.put(
    "/{album_id}",
    dependencies=[Depends(verificar_api_key)]
)
def actualizar_album(
    album_id: int,
    album: AlbumUpdate
):
    resultado = album_crud.actualizar_album(
        album_id,
        album.model_dump()
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Álbum no encontrado"
        )

    return resultado[0]


# PATCH: actualización parcial (requiere API Key)

@router.patch(
    "/{album_id}",
    dependencies=[Depends(verificar_api_key)]
)
def actualizar_parcial_album(
    album_id: int,
    album: AlbumPatch
):
    datos = album.model_dump(exclude_unset=True)

    if not datos:
        raise HTTPException(
            status_code=422,
            detail="Debes enviar al menos un campo para actualizar"
        )

    resultado = album_crud.actualizar_album(
        album_id,
        datos
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Álbum no encontrado"
        )

    return resultado[0]


# DELETE: eliminar álbum (requiere API Key)

@router.delete(
    "/{album_id}",
    dependencies=[Depends(verificar_api_key)]
)
def eliminar_album(album_id: int):
    resultado = album_crud.eliminar_album(album_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Álbum no encontrado"
        )

    return {
        "mensaje": "Álbum eliminado correctamente"
    }
