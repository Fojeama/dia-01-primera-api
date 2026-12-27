from fastapi import FastAPI

#Creamos la aplicación
app = FastAPI(
    title="Mi primera API",
    description="Proyecto de aprendizaje de FastAPI",
    version="1.0.0"
)

# Endpoint 1: página principal
@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a mi primera API",
        "estado": "Funcionando"
    }

# Endpoint 2: saludo personalizado
@app.get("/saludo")
def saludo(nombre: str = "Desarrollador"):
    return {
        "mensaje": f"Hola, {nombre}!",
        "autor": "Mi primera API"
    }

# Endpoint 3: estado del servidor
@app.get("/estado")
def estado():
    return {
        "servidor": "Activo",
        "operativo": True
    }

# Endpoint 4: versión de la API
@app.get("/version")
def version():
    return {
        "aplicacion": "Mi primera API",
        "version": "1.0.0",
        "tecnologia": "FastAPI"
    }

