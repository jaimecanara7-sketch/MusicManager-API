from datetime import date, timedelta

import pytest
from pydantic import ValidationError

from app.schemas.artistas import ArtistaCreate, ArtistaPatch
from app.schemas.albumes import AlbumCreate, AlbumPatch
from app.schemas.canciones import CancionCreate, CancionPatch
from app.schemas.generos import GeneroCreate, GeneroPatch


def test_artista_rechaza_nombre_solo_espacios():
    with pytest.raises(ValidationError):
        ArtistaCreate(nombre="   ")


def test_artista_rechaza_fecha_futura():
    with pytest.raises(ValidationError):
        ArtistaCreate(nombre="Prueba", fecha_nacimiento=date.today() + timedelta(days=1))


def test_album_rechaza_titulo_vacio():
    with pytest.raises(ValidationError):
        AlbumCreate(titulo="   ")


def test_album_rechaza_fecha_futura():
    with pytest.raises(ValidationError):
        AlbumCreate(titulo="Prueba", fecha_lanzamiento=date.today() + timedelta(days=1))


def test_cancion_rechaza_duracion_negativa():
    with pytest.raises(ValidationError):
        CancionCreate(titulo="Prueba", duracion=-1)


def test_cancion_rechaza_id_no_positivo():
    with pytest.raises(ValidationError):
        CancionCreate(titulo="Prueba", album_id=0)


def test_genero_rechaza_nombre_vacio():
    with pytest.raises(ValidationError):
        GeneroCreate(nombre="   ")


def test_patch_solo_incluye_campos_enviados():
    datos = ArtistaPatch(pais="España").model_dump(exclude_unset=True)
    assert datos == {"pais": "España"}


def test_patch_album_parcial():
    datos = AlbumPatch(titulo="Nuevo título").model_dump(exclude_unset=True)
    assert datos == {"titulo": "Nuevo título"}


def test_patch_cancion_parcial():
    datos = CancionPatch(duracion=180).model_dump(exclude_unset=True)
    assert datos == {"duracion": 180}


def test_patch_genero_parcial():
    datos = GeneroPatch(descripcion="Descripción").model_dump(exclude_unset=True)
    assert datos == {"descripcion": "Descripción"}
