from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ArtistaCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str = Field(min_length=1, max_length=150)
    biografia: str | None = Field(default=None, max_length=1000)
    pais: str | None = Field(default=None, max_length=100)
    fecha_nacimiento: date | None = None

    @field_validator("nombre", "pais", "biografia")
    @classmethod
    def validar_texto(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El campo no puede estar vacío")
        return valor

    @field_validator("fecha_nacimiento")
    @classmethod
    def validar_fecha(cls, valor):
        if valor is not None and valor > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")
        return valor


class ArtistaUpdate(ArtistaCreate):
    pass


class ArtistaPatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str | None = Field(default=None, min_length=1, max_length=150)
    biografia: str | None = Field(default=None, max_length=1000)
    pais: str | None = Field(default=None, max_length=100)
    fecha_nacimiento: date | None = None

    @field_validator("nombre", "pais", "biografia")
    @classmethod
    def validar_texto(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El campo no puede estar vacío")
        return valor

    @field_validator("fecha_nacimiento")
    @classmethod
    def validar_fecha(cls, valor):
        if valor is not None and valor > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")
        return valor
