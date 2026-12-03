
# MusicManager API

API REST desarrollada con **FastAPI**, **Pydantic** y **Supabase (PostgreSQL)** para gestionar un catálogo musical.

## Funcionalidades

- CRUD de artistas, álbumes, canciones y géneros.
- Gestión de relaciones artista–álbum y artista–canción.
- Consulta de discografía de un artista, incluyendo álbumes, canciones y géneros.
- Validación de datos mediante Pydantic.
- Actualización completa mediante `PUT` y parcial mediante `PATCH`.
- Autenticación mediante API Key para operaciones de escritura.
- Consultas públicas mediante endpoints `GET`.
- Documentación interactiva con Swagger UI y ReDoc.
- Endpoint de salud para comprobaciones de disponibilidad.

## Tecnologías

- Python 3.11+
- FastAPI
- Pydantic
- Supabase
- PostgreSQL
- Uvicorn
- Pytest

## Requisitos

- Python 3.11 o superior.
- Un proyecto Supabase existente con las tablas y relaciones utilizadas por la aplicación.

> Este proyecto conserva el esquema existente de Supabase. No ejecuta migraciones ni modifica automáticamente las tablas.

## Instalación local (Windows PowerShell)

Crear el entorno virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar dependencias:

```powershell
pip install -r requirements.txt
```

Crear el archivo de configuración:

```powershell
Copy-Item .env.example .env
```

Configurar en `.env` las siguientes variables:

```env
SUPABASE_URL=
SUPABASE_KEY=
MUSICMANAGER_API_KEY=
```

No publiques este archivo ni compartas sus valores.

## Ejecución

Iniciar el servidor:

```powershell
python -m uvicorn app.main:app --reload
```

Direcciones locales:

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
| `/relaciones/...` | Consultar, asociar y eliminar relaciones |

## Autenticación

MusicManager API utiliza un sistema de autenticación mediante API Key.

- Las operaciones `GET` son públicas.
- Las operaciones `POST`, `PUT`, `PATCH` y `DELETE` requieren autenticación.
- La clave se envía mediante la cabecera HTTP `X-API-Key`.
- Swagger permite introducir la clave mediante el botón `Authorize`.

Ejemplo de cabecera:

```http
X-API-Key: TU_API_KEY
```

Las claves se almacenan en variables de entorno y no deben incluirse en el código ni en GitHub.

## Pruebas

Ejecutar las pruebas:

```powershell
pytest -q
```

Las pruebas de esquemas no necesitan conexión con Supabase.

## Despliegue en Render

1. Conectar el repositorio de GitHub con Render.
2. Crear un servicio web utilizando la configuración de `render.yaml`.
3. Configurar las variables de entorno:
   - `SUPABASE_URL`
   - `SUPABASE_KEY`
   - `MUSICMANAGER_API_KEY`
4. Revisar la configuración CORS.
5. Comprobar la API mediante su dominio público.

Render proporciona HTTPS para los dominios `onrender.com`.

## Seguridad

- El archivo `.env` está excluido mediante `.gitignore`.
- No publicar claves de Supabase ni API Keys.
- Mantener protegidas las credenciales de acceso a la base de datos.
- Configurar CORS únicamente para los orígenes necesarios.
- Aplicar políticas RLS y permisos adecuados en Supabase.
- No exponer claves privadas en aplicaciones frontend.

## Esquema de datos

La aplicación utiliza las tablas existentes:

- `artistas`
- `albumes`
- `canciones`
- `generos`
- `artistas_albumes`
- `artistas_canciones`

No se incluyen migraciones destructivas.
