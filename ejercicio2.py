from fastapi import FastAPI

# Creamos la aplicación
app = FastAPI(
    title = "Ejercicio 2",
    description = "Calculadora",
    version = "1"
)

# Primer endpoint: Sumar
@app.get("/sumar")

def suma(a: float = 0, b: float = 0):
    c = a + b
    return {
        "operacion": "suma",
        "a": a,
        "b": b,
        "resultado": c
    }
