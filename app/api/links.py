from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.db.session import get_db
from app.schemas.link import LinkCreate, LinkResponse
from app.services.link_service import LinkService

router = APIRouter()

@router.post("/links", response_model=LinkResponse, status_code=status.HTTP_201_CREATED)
async def create_link(link_in: LinkCreate, db: AsyncSession = Depends(get_db)):
    service = LinkService(db)
    link = await service.create_short_link(str(link_in.original_url), link_in.expires_in_days)
    
    return LinkResponse(
        code=link.code,
        short_url=f"{settings.BASE_URL}/{link.code}",
        original_url=link.original_url,
        created_at=link.created_at,
        expires_at=link.expires_at
    )
