from fastapi import FastAPI
from app.routers import health
from app.database import Base, engine
from app import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Financial Tracker API")
app.include_router(health.router)

@app.get("/")
def read_root():
    return {"message": "Finance Tracker API is running"}

