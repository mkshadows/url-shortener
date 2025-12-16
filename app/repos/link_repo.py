from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.link import Link


class LinkRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, original_url: str, expires_at=None) -> Link:
        link = Link(original_url=original_url, expires_at=expires_at)
        self.session.add(link)
        await self.session.flush()
        return link

    async def update_code(self, link_id: int, code: str) -> None:
        stmt = update(Link).where(Link.id == link_id).values(code=code)
        await self.session.execute(stmt)

    async def get_by_code(self, code: str) -> Optional[Link]:
        stmt = select(Link).where(Link.code == code)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def increment_clicks(self, link_id: int) -> None:
        stmt = update(Link).where(Link.id == link_id).values(
            clicks=Link.clicks + 1,
            last_accessed_at=datetime.now(timezone.utc)
        )
        await self.session.execute(stmt)
