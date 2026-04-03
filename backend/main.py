from fastapi import FastAPI
from core.config import settings

app = FastAPI(title=settings.POJECT_TITLE,version=settings.POJECT_VERSION)

@app.get("/")
def hello():
    return {"msg":"Hello FastAPI!"}