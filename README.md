# FastAPI – Social Posts API

API REST desarrollada con **FastAPI** y **PostgreSQL** que permite gestionar usuarios y publicaciones. Incluye autenticación mediante **JWT** y un sistema de votaciones.

## Tecnologías

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- SQLModel
- Pydantic
- JWT (autenticación)
- Pytest
- Git

## Funcionalidades

- Registro de usuarios.
- Inicio de sesión con autenticación JWT.
- Creación de publicaciones.
- Votación de publicaciones.

## Estructura del proyecto

```text
fastapi/
├── app/
├── tests/
├── .gitignore
├── requirements.txt 
└── README.md
```

## Requisitos

- Python 3.10 o superior.
- PostgreSQL.

## Instalación

Clona el repositorio:

```bash
git clone https://github.com/auroraramosferrer/fastapi.git
cd fastapi
```

Crea y activa un entorno virtual:

```bash
python -m venv venv
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración

La conexión con PostgreSQL se configura mediante variables de entorno del sistema.

Configura las variables necesarias antes de iniciar la aplicación.

## Ejecución

Inicia el servidor con:

```bash
uvicorn app.main:app --reload
```

La documentación interactiva estará disponible en:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Tests

El proyecto utiliza Pytest para ejecutar las pruebas:

```bash
pytest
```

Para obtener información detallada:

```bash
pytest -v
```

## Autor

Desarrollado como proyecto personal para practicar el desarrollo de APIs REST con FastAPI, persistencia de datos, autenticación y testing.
