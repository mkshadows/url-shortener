from fastapi import APIRouter

from app.api import links

api_router = APIRouter()
api_router.include_router(links.router, tags=["links"])
