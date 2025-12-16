from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.main import api_router
from app.core.config import settings
from app.db.session import get_db

app = FastAPI(title="URL Shortener")

app.include_router(api_router, prefix="/api/v1")

@app.get("/{code}")
async def redirect_to_original(code: str, db: AsyncSession = Depends(get_db)):
    from fastapi import HTTPException
    from fastapi.responses import RedirectResponse

    from app.services.link_service import LinkService
    
    service = LinkService(db)
    original_url = await service.get_original_url(code)
    
    if not original_url:
        raise HTTPException(status_code=404, detail="Link not found or expired")
        
    return RedirectResponse(url=original_url)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
