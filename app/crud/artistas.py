
from app.database import supabase


def listar_artistas():
    resultado = supabase.table("artistas").select("*").execute()
    return resultado.data


def obtener_artista(artista_id: int):
    resultado = supabase.table("artistas").select("*").eq(
        "id", artista_id
    ).execute()

    return resultado.data


def crear_artista(datos: dict):
    resultado = supabase.table("artistas").insert(
        datos
    ).execute()

    return resultado.data


def actualizar_artista(artista_id: int, datos: dict):
    resultado = supabase.table("artistas").update(
        datos
    ).eq("id", artista_id).execute()

    return resultado.data


def eliminar_artista(artista_id: int):
    resultado = supabase.table("artistas").delete().eq(
        "id", artista_id
    ).execute()

    return resultado.data


def obtener_discografia_artista(artista_id: int):
    # Obtener los datos del artista
    artista = supabase.table("artistas").select(
        "*"
    ).eq("id", artista_id).execute()

    if not artista.data:
        return []

    datos_artista = artista.data[0]

    # Obtener los álbumes del artista
    albumes = supabase.table("artistas_albumes").select(
        "albumes(id, titulo, fecha_lanzamiento)"
    ).eq("artista_id", artista_id).execute()

    # Obtener las canciones y sus géneros
    canciones = supabase.table("artistas_canciones").select(
        "canciones(id, titulo, duracion, album_id, genero_id, "
        "generos(id, nombre, descripcion))"
    ).eq("artista_id", artista_id).execute()

    datos_artista["albumes"] = [
        registro["albumes"]
        for registro in albumes.data
        if registro["albumes"]
    ]

    datos_artista["canciones"] = [
        registro["canciones"]
        for registro in canciones.data
        if registro["canciones"]
    ]

    return datos_artista
