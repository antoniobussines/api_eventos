# API DE CREACION DE USUARIOS Y EVENTOS

esta **API** esta construida en **FastAPI** contando con generacion de eventos con un sistema de seguridad e autenticacion por roles y tockens

# caracteristicas principales

- Autenticación con **JWT** (login, registro, roles).
- Gestión de usuarios (crear, listar, editar, eliminar).
- Gestión de eventos (crear, listar, editar, eliminar).
- Reportes de eventos (ej. con Celery).
- Exportación de datos (CSV/Excel).
- Endpoint `/auth/me` para obtener datos del usuario autenticado.
-  Documentación interactiva con Swagger/OpenAPI.

## REQUISITOS
- Python 3.10+
- FastAPI
- SQLAlchemy
- Postgres
- Uvicorn
- jose / passlib (para JWT y hashing de contraseñas)
- Celery x

## INSTALACION

'''bash
git https://github.com/antoniobussines/api_eventos
cd autamtizacion_api_eventos

## EJECUCION 
en caso de usar docker 

docker compose build --no-cache esto construye el programa instalando las dependencias necesarias para su funcionamiento
docker compose up una ves construida con esto levantas todos los servicios FastAPI, CELERY, Postgress, etc
con eso ya estaria listo para funcionar
**En caso de no usar docker**
se debera levantar cada servicio en consolas separadas

**Postgres**
docker run --name postgres -e POSTGRES_USER=user -e POSTGRES_PASSWORD=pass -e POSTGRES_DB=dbname -p 5432:5432 -d postgres

**FastAPI**
uvicorn main:app --reload --host 0.0.0.0 --port 8000

**Celery**
celery -A app.celery_app worker --loglevel=info

cada uno debe iniciarse en una consola diferente 
