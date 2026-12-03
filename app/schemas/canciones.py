from pydantic import BaseModel, ConfigDict, Field, field_validator


class CancionCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    titulo: str = Field(min_length=1, max_length=200)
    duracion: int | None = Field(default=None, gt=0, le=86400)
    album_id: int | None = Field(default=None, gt=0)
    genero_id: int | None = Field(default=None, gt=0)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor):
        if not valor.strip():
            raise ValueError("El título no puede estar vacío")
        return valor


class CancionUpdate(CancionCreate):
    pass


class CancionPatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    titulo: str | None = Field(default=None, min_length=1, max_length=200)
    duracion: int | None = Field(default=None, gt=0, le=86400)
    album_id: int | None = Field(default=None, gt=0)
    genero_id: int | None = Field(default=None, gt=0)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor):
        if valor is not None and not valor.strip():
            raise ValueError("El título no puede estar vacío")
        return valor
