from fastapi import FastAPI, HTTPException

# Creamos la aplicación
app = FastAPI(
    title = "Ejercicio 3",
    description = "Calculadora Ampliada",
    version = "1"
)

# Primer endpoint: Restar
@app.get("/restar")
def resta(a: float = 0, b: float = 0):
    c = a - b
    return {
        "operacion": "resta",
        "a": a,
        "b": b,
        "resultado": c
    }

# Segundo endpoint: Multiplicar
@app.get("/multiplicar")
def multiplica(a: float = 0, b: float = 0):
    c = a * b
    return {
        "operacion": "multiplica",
        "a": a,
        "b": b,
        "resultado": c
    }

# Tercer endpoint: Dividir
@app.get("/dividir")
def divide(a: float = 0, b: float = 0):
    if b == 0:
        raise HTTPException(
            status_code = 400,
            detail = "No se puede dividir entre cero"
        )
    c = a / b
    
    return {
        "operacion": "divide",
        "a": a,
        "b": b,
        "resultado": c
    }