from fastapi import FastAPI
from app.api import cv, search

app = FastAPI(title="RAG Sistema de CVs")

# Incluir las rutas modulares
app.include_router(cv.router)
app.include_router(search.router)

@app.get("/")
def health_check():
    return {"status": "ok", "project": "RAG CVs"}
