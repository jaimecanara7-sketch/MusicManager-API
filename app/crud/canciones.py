
from app.database import supabase


# Obtener todas las canciones
def listar_canciones():
    resultado = supabase.table("canciones").select("*").execute()
    return resultado.data


# Obtener una canción por ID
def obtener_cancion(cancion_id: int):
    resultado = supabase.table("canciones").select("*").eq(
        "id", cancion_id
    ).execute()
    return resultado.data


# Crear una canción
def crear_cancion(datos: dict):
    resultado = supabase.table("canciones").insert(
        datos
    ).execute()
    return resultado.data


# Actualizar una canción
def actualizar_cancion(cancion_id: int, datos: dict):
    resultado = supabase.table("canciones").update(
        datos
    ).eq("id", cancion_id).execute()
    return resultado.data


# Eliminar una canción
def eliminar_cancion(cancion_id: int):
    resultado = supabase.table("canciones").delete().eq(
        "id", cancion_id
    ).execute()
    return resultado.data
