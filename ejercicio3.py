from fastapi import FastAPI

# Creamos la aplicación
app = FastAPI(
    title = "Ejercicio 3",
    description = "Calculadora Ampliada",
    version = "1"
)

# Primer endpoint: Restar
@app.get("/restar")
def resta(a: int = 0, b: int = 0):
    c = a - b
    return{
        "resultado": f"{a} - {b} = {c}"
    }

# Segundo endpoint: Multiplicar
@app.get("/multiplicar")
def multiplica(a: int = 0, b: int = 0):
    c = a * b
    return{
        "resultado": f"{a} * {b} = {c}"
    }

# Tercer endpoint: Dividir
@app.get("/dividir")
def divide(a: int = 0, b: int = 0):
    if b != 0:
            c = a / b
            return{
                 "resultado": f"{a} / {b} = {c}"
            }
    else:
        return{
             "Error: No se puede dividir entre cero."
        }