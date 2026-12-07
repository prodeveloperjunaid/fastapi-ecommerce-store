from fastapi import FastAPI

app = FastAPI(title="Mini E-Commerce API")


@app.get("/")
def home():
    return {"message": "E-Commerce API is running"}