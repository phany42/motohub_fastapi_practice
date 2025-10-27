from fastapi import FastAPI
from app.database import init_db
from app.routers import auth, bikes

app = FastAPI(title="MotoHub API")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def home():
    return {"message": "MotoHub backend online ✌️"}

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(bikes.router, prefix="/bikes", tags=["bikes"])
