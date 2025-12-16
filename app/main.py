from fastapi import FastAPI

from app.api.main import api_router
from app.core.config import settings

app = FastAPI(title="URL Shortener")

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "ok"}
