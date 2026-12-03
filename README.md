# MusicManager API

API REST desarrollada con **FastAPI**, **Pydantic** y **Supabase (PostgreSQL)** para gestionar un catálogo musical.

## Funcionalidades

- CRUD de artistas, álbumes, canciones y géneros.
- Relaciones artista–álbum y artista–canción.
- Consulta de discografía de un artista, incluyendo álbumes, canciones y géneros.
- Validación de datos con Pydantic.
- Actualización completa mediante `PUT` y parcial mediante `PATCH`.
- Documentación interactiva con Swagger UI y ReDoc.
- Endpoint de salud para comprobaciones de despliegue.

## Requisitos

- Python 3.11 o superior.
- Un proyecto Supabase existente con las tablas y relaciones que utiliza la aplicación.

> Este proyecto conserva el esquema de Supabase existente. No ejecuta migraciones ni crea, elimina o modifica tablas automáticamente.

## Instalación local (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `.env` y añade la URL y la clave privada de Supabase. Para el backend utiliza una clave secreta apropiada; nunca la incluyas en código frontend ni en GitHub.

Arranca el servidor:

```powershell
python -m uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health: http://127.0.0.1:8000/health

## Endpoints principales

| Recurso | Operaciones |
|---|---|
| `/artistas/` | GET, POST |
| `/artistas/{id}` | GET, PUT, PATCH, DELETE |
| `/artistas/{id}/discografia` | GET |
| `/albumes/` | GET, POST |
| `/albumes/{id}` | GET, PUT, PATCH, DELETE |
| `/canciones/` | GET, POST |
| `/canciones/{id}` | GET, PUT, PATCH, DELETE |
| `/generos/` | GET, POST |
| `/generos/{id}` | GET, PUT, PATCH, DELETE |
| `/relaciones/...` | Consultar, asociar y eliminar relaciones existentes |

`PUT` conserva el comportamiento de actualización completa. `PATCH` modifica solo los campos enviados. Un `PATCH` sin campos devuelve HTTP 422.

## Pruebas

```powershell
pytest -q
```

Las pruebas unitarias de esquemas no necesitan conectarse a Supabase. Las operaciones de integración deben probarse en Swagger con datos de prueba controlados.

## Despliegue en Render

1. Sube el proyecto a un repositorio GitHub privado o público, asegurándote de que `.env` está excluido.
2. En Render, crea un servicio web desde el repositorio y utiliza `render.yaml` (Blueprint).
3. Configura `SUPABASE_URL` y `SUPABASE_SECRET_KEY` como variables secretas en Render.
4. Revisa `CORS_ORIGINS` y sustituye el dominio de ejemplo por el dominio real de tu frontend. Si no tienes frontend, deja una lista vacía o usa los orígenes que realmente necesites.
5. Render proporciona HTTPS para el dominio `onrender.com`.

La aplicación no necesita certificados TLS propios cuando se sirve detrás del proxy HTTPS de Render.

## Seguridad antes de producción

- No publiques `.env` ni claves de Supabase.
- Rota cualquier clave que se haya compartido accidentalmente.
- Configura políticas RLS y permisos mínimos en Supabase según el uso previsto.
- Los endpoints de escritura actuales no incorporan autenticación de usuario. Antes de ofrecer la API públicamente a terceros, añade autenticación/autorización y limita quién puede crear, modificar o eliminar datos.
- Configura CORS solo para los dominios que deban consumir la API desde navegador.
- No expongas la clave `service_role` en aplicaciones cliente.

## Nota sobre el esquema de datos

La aplicación espera que las tablas existentes se llamen `artistas`, `albumes`, `canciones`, `generos`, `artistas_albumes` y `artistas_canciones`, con las columnas y claves foráneas que ya utiliza el proyecto. No se incluyen migraciones destructivas.
