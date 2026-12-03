
from pydantic import BaseModel, Field


class ArtistaAlbumCreate(BaseModel):
    artista_id: int = Field(gt=0)
    album_id: int = Field(gt=0)


class ArtistaCancionCreate(BaseModel):
    artista_id: int = Field(gt=0)
    cancion_id: int = Field(gt=0)
