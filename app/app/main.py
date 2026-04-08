from fastapi import FastAPI
from routers.book_router import router

app = FastAPI(title="API de Livros - Jean", version="1.0.0")

app.include_router(router)

@app.get("/")
def home():
    return {"status": "Online", "database": "MongoDB"}