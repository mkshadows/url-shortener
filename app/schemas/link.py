from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, HttpUrl


class LinkCreate(BaseModel):
    original_url: HttpUrl
    expires_in_days: Optional[int] = Field(None, ge=1, le=365, description="Expiration in days (1-365)")

class LinkResponse(BaseModel):
    code: str
    short_url: str
    original_url: HttpUrl
    created_at: datetime
    expires_at: Optional[datetime]
