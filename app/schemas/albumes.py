from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class AlbumCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    titulo: str = Field(min_length=1, max_length=200)
    fecha_lanzamiento: date | None = None

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor):
        if not valor.strip():
            raise ValueError("El título no puede estar vacío")
        return valor

    @field_validator("fecha_lanzamiento")
    @classmethod
    def validar_fecha(cls, valor):
        if valor is not None and valor > date.today():
            raise ValueError("La fecha de lanzamiento no puede ser futura")
        return valor


class AlbumUpdate(AlbumCreate):
    pass


class AlbumPatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    titulo: str | None = Field(default=None, min_length=1, max_length=200)
    fecha_lanzamiento: date | None = None

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El título no puede estar vacío")
        return valor

    @field_validator("fecha_lanzamiento")
    @classmethod
    def validar_fecha(cls, valor):
        if valor is not None and valor > date.today():
            raise ValueError("La fecha de lanzamiento no puede ser futura")
        return valor
