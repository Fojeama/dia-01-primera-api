from fastapi import FastAPI

# Creamos la aplicación
app = FastAPI(
    title = "Ejercicio 1",
    description = "Primer ejercicio con endpoints",
    version = "1"
)

# Primer endpoint: Información
@app.get("/informacion")
def info():
    return {
        "nombre_aplicacion": "Ejercicio1",
        "desarrollador": "Fran",
        "lenguaje": "Python",
        "framework": "FastAPI"
    }

