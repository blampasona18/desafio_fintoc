from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "API activa", "mensaje": "Listo para el desafío Fintoc"}

@app.get("/ping")
def pong():
    return "pong"