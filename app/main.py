
from fastapi import FastAPI
from app.routes import router
from app.database import engine, Base
from app import models

app = FastAPI(
    title="Real Estate Search API",
    description="High-volume Property Search API",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Real Estate Search API is running!",
        "status": "success"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}

app = FastAPI(
    title="Real Estate Search API",
    description="High-volume Property Search API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)

from app.auth_routes import router as auth_router

app.include_router(router)
app.include_router(auth_router)