from datetime import datetime, timedelta, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.link import Link
from app.repos.link_repo import LinkRepository
from app.utils.base62 import encode


class LinkService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = LinkRepository(session)

    async def create_short_link(self, original_url: str, expires_in_days: int = None) -> Link:
        if expires_in_days is None:
            expires_in_days = settings.DEFAULT_TTL_DAYS
            
        expires_at = datetime.now(timezone.utc) + timedelta(days=expires_in_days)
        
        async with self.session.begin():
            link = await self.repo.create(original_url, expires_at)
            code = encode(link.id)
            await self.repo.update_code(link.id, code)
            link.code = code # Update in memory object as well
            
        return link

    async def get_original_url(self, code: str) -> str | None:
        link = await self.repo.get_by_code(code)
        if not link:
            return None
            
        if link.expires_at and link.expires_at < datetime.now(timezone.utc):
            return None
            
        return link.original_url
