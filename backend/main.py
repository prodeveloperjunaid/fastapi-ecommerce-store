from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.connection import create_db_and_tables
from schemas import product
from routers import products


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Mini E-Commerce API", lifespan=lifespan)
app.include_router(products.router)


@app.get("/")
def home():
    return {"message": "E-Commerce API is running"}