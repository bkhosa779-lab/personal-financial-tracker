from fastapi import FastAPI
from app.routers import health
from app.database import Base, engine
from app import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Financial Tracker API")
app.include_router(health.router)

@app.get("/")
def read_root():
    return {"message": "Finance Tracker API is runnig"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello {name}, welcome to the Finance Tracker API!"}

@app.get("/double/{number}")
def double_number(number: int):
    return {"result": number * 2}

@app.get("/add/{a}/{b}")
def add_numbers(a: int, b: int):
    return {"result": a + b}