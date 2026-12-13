from datetime import datetime
from pydantic import BaseModel


class CourseCreate(BaseModel):
    name : str

class CourseOut(BaseModel):
    id: int
    name: str
    created_at: datetime