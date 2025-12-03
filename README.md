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
git