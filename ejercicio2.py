from fastapi import FastAPI

# Creamos la aplicación
app = FastAPI(
    title = "Ejercicio 2",
    description = "Calculadora",
    version = "1"
)

# Primer endpoint: Sumar
@app.get("/sumar")

def suma(a: int = 0, b: int = 0):
    c = a + b
    return {
        "operacion": "suma",
        "a": a,
        "b": b,
        "resultado": c
    }
