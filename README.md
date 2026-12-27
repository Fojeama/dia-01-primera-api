# Mi primera API con FastAPI

## Descripción

Este proyecto consiste en el desarrollo de una API REST básica utilizando Python y FastAPI como parte de mi formación como desarrollador backend.

La aplicación dispone de varios endpoints que permiten consultar información, enviar parámetros y obtener respuestas en formato JSON.

## Tecnologías utilizadas

- Python
- FastAPI
- Uvicorn
- HTTP
- JSON
- Git

## Instalación

Clonar el repositorio:

git clone https://github.com/Fojeama/dia-01-primera-api.git

Acceder a la carpeta:

cd dia-01-primera-api

Crear un entorno virtual:

python -m venv .venv

Activar el entorno virtual en Windows:

.\.venv\Scripts\Activate.ps1

Instalar dependencias:

python -m pip install -r requirements.txt

## Ejecución

Iniciar el servidor:

fastapi dev main.py

La API estará disponible en:

http://127.0.0.1:8000

Documentación interactiva (Swagger):

http://127.0.0.1:8000/docs

## Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Página principal |
| GET | `/saludo` | Saludo personalizado |
| GET | `/estado` | Estado del servidor |
| GET | `/version` | Información de versión |

## Objetivos de aprendizaje

- Comprender el funcionamiento de una API REST.
- Crear endpoints con FastAPI.
- Trabajar con métodos HTTP.
- Recibir parámetros mediante URL.
- Generar respuestas JSON.
- Probar endpoints mediante Swagger UI.

## Autor

Desarrollado como proyecto práctico de aprendizaje de Python y Backend.