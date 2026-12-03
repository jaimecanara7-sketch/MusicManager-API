
from app.database import supabase


# Obtener todos los álbumes
def listar_albumes():
    resultado = supabase.table("albumes").select("*").execute()
    return resultado.data


# Obtener un álbum por ID
def obtener_album(album_id: int):
    resultado = supabase.table("albumes").select("*").eq(
        "id", album_id
    ).execute()
    return resultado.data


# Crear un álbum
def crear_album(datos: dict):
    resultado = supabase.table("albumes").insert(
        datos
    ).execute()
    return resultado.data


# Actualizar un álbum
def actualizar_album(album_id: int, datos: dict):
    resultado = supabase.table("albumes").update(
        datos
    ).eq("id", album_id).execute()
    return resultado.data


# Eliminar un álbum
def eliminar_album(album_id: int):
    resultado = supabase.table("albumes").delete().eq(
        "id", album_id
    ).execute()
    return resultado.data
