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

    async def get_original_url(self, code: str) -> Link | None:
        link = await self.repo.get_by_code(code)
        if not link:
            return None
            
        if link.expires_at:
            expires_at = link.expires_at
            if expires_at.tzinfo is None:
                expires_at = expires_at.replace(tzinfo=timezone.utc)
                
            if expires_at < datetime.now(timezone.utc):
                return None
            
        return link

    async def record_visit(self, link: Link) -> None:
        async with self.session.begin():
            await self.repo.increment_clicks(link.id)
