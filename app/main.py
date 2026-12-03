
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from postgrest.exceptions import APIError
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
import os

from app.limiter import limiter
from app import auth
from app.routers import artistas, albumes, canciones, generos, relaciones, spotify


app = FastAPI(
    title="MusicManager API",
    summary="API REST para gestionar un catálogo musical.",
    description=(
        "MusicManager API permite gestionar artistas, álbumes, canciones y géneros, "
        "además de consultar y administrar sus relaciones. "
        "La documentación interactiva está disponible en /docs."
    ),
    version="1.1.0",
    contact={"name": "MusicManager API"},
    license_info={"name": "Uso educativo / proyecto personal"},
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Configuración de SlowAPI.
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)


# Configuración CORS.
_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:3000,http://127.0.0.1:3000"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in _origins.split(",")
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-API-Key"],
)


@app.exception_handler(APIError)
async def gestionar_error_supabase(request: Request, error: APIError):
    codigo = getattr(error, "code", None)

    if codigo == "23503":
        return JSONResponse(
            status_code=422,
            content={
                "error": "Referencia inexistente",
                "mensaje": "El artista, álbum, canción o género indicado no existe",
            },
        )

    if codigo == "23505":
        return JSONResponse(
            status_code=409,
            content={
                "error": "Registro duplicado",
                "mensaje": "Ya existe un registro con esos datos",
            },
        )

    if codigo == "23502":
        return JSONResponse(
            status_code=422,
            content={
                "error": "Campo obligatorio",
                "mensaje": "Falta un campo obligatorio",
            },
        )

    if codigo == "23514":
        return JSONResponse(
            status_code=422,
            content={
                "error": "Restricción incumplida",
                "mensaje": "Los datos introducidos no cumplen las restricciones",
            },
        )

    return JSONResponse(
        status_code=400,
        content={
            "error": "Error en la base de datos",
            "mensaje": "No se ha podido completar la operación",
        },
    )


@app.get("/", tags=["Estado"], summary="Información de la API")
def inicio():
    return {
        "nombre": "MusicManager API",
        "version": app.version,
        "estado": "Funcionando correctamente",
        "documentacion": "/docs",
    }


@app.get("/health", tags=["Estado"], summary="Comprobación de disponibilidad")
@limiter.limit("100/minute")
def health_check(request: Request):
    return {"status": "ok"}


app.include_router(artistas.router)
app.include_router(albumes.router)
app.include_router(canciones.router)
app.include_router(generos.router)
app.include_router(relaciones.router)
app.include_router(spotify.router)
app.include_router(auth.router)