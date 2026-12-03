from typing import TypedDict


class Cliente(TypedDict):
    id: int
    nombre: str
    apellidos: str
    email: str
    telefono: str | None
    empresa: str | None
    fecha_creacion: str