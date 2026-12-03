from pydantic import BaseModel, ConfigDict, Field, field_validator


class GeneroCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str = Field(min_length=1, max_length=100)
    descripcion: str | None = Field(default=None, max_length=500)

    @field_validator("nombre", "descripcion")
    @classmethod
    def validar_texto(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El campo no puede estar vacío")
        return valor


class GeneroUpdate(GeneroCreate):
    pass


class GeneroPatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str | None = Field(default=None, min_length=1, max_length=100)
    descripcion: str | None = Field(default=None, max_length=500)

    @field_validator("nombre", "descripcion")
    @classmethod
    def validar_texto(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El campo no puede estar vacío")
        return valor
