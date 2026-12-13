from datetime import datetime

from pydantic import BaseModel


class DocumentOut(BaseModel):
    id: int
    course_id: int
    filename: str
    status: str
    error: str | None = None
    pages_count: int | None = None
    created_at: datetime
