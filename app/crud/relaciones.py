
from app.database import supabase


# RELACIONES ARTISTAS - ÁLBUMES

def listar_albumes_artista(artista_id: int):
    resultado = supabase.table("artistas_albumes").select(
        "albumes(id, titulo, fecha_lanzamiento)"
    ).eq("artista_id", artista_id).execute()

    return [
        album["albumes"]
        for album in resultado.data
    ]


def listar_artistas_album(album_id: int):
    resultado = supabase.table("artistas_albumes").select(
        "artistas(id, nombre, pais)"
    ).eq("album_id", album_id).execute()

    return [
        artista["artistas"]
        for artista in resultado.data
    ]


def asociar_artista_album(artista_id: int, album_id: int):
    resultado = supabase.table("artistas_albumes").insert({
        "artista_id": artista_id,
        "album_id": album_id
    }).execute()

    return resultado.data


def eliminar_artista_album(artista_id: int, album_id: int):
    resultado = supabase.table("artistas_albumes").delete().eq(
        "artista_id", artista_id
    ).eq("album_id", album_id).execute()

    return resultado.data


# RELACIONES ARTISTAS - CANCIONES

def listar_canciones_artista(artista_id: int):
    resultado = supabase.table("artistas_canciones").select(
        "canciones(id, titulo, duracion, album_id, genero_id)"
    ).eq("artista_id", artista_id).execute()

    return [
        cancion["canciones"]
        for cancion in resultado.data
    ]


def listar_artistas_cancion(cancion_id: int):
    resultado = supabase.table("artistas_canciones").select(
        "artistas(id, nombre, pais)"
    ).eq("cancion_id", cancion_id).execute()

    return [
        artista["artistas"]
        for artista in resultado.data
    ]


def asociar_artista_cancion(artista_id: int, cancion_id: int):
    resultado = supabase.table("artistas_canciones").insert({
        "artista_id": artista_id,
        "cancion_id": cancion_id
    }).execute()

    return resultado.data


def eliminar_artista_cancion(artista_id: int, cancion_id: int):
    resultado = supabase.table("artistas_canciones").delete().eq(
        "artista_id", artista_id
    ).eq("cancion_id", cancion_id).execute()

    return resultado.data


# INFORMACIÓN DE GÉNEROS

def obtener_genero_cancion(cancion_id: int):
    resultado = supabase.table("canciones").select(
        "generos(id, nombre, descripcion)"
    ).eq("id", cancion_id).execute()

    if not resultado.data:
        return []

    return resultado.data[0]["generos"]
