
from app.database import supabase


# Obtener todos los géneros
def listar_generos():
    resultado = supabase.table("generos").select("*").execute()
    return resultado.data


# Obtener un género por ID
def obtener_genero(genero_id: int):
    resultado = supabase.table("generos").select("*").eq(
        "id", genero_id
    ).execute()
    return resultado.data


# Crear un género
def crear_genero(datos: dict):
    resultado = supabase.table("generos").insert(
        datos
    ).execute()
    return resultado.data


# Actualizar un género
def actualizar_genero(genero_id: int, datos: dict):
    resultado = supabase.table("generos").update(
        datos
    ).eq("id", genero_id).execute()
    return resultado.data


# Eliminar un género
def eliminar_genero(genero_id: int):
    resultado = supabase.table("generos").delete().eq(
        "id", genero_id
    ).execute()
    return resultado.data
