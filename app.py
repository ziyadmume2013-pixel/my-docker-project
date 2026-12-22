from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="My Dockerized Python API")

@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Hello from Ubuntu WSL + Docker!",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/items/{item_name}")
def read_item(item_name: str, count: int = 1):
    return {"item": item_name, "count": count}
