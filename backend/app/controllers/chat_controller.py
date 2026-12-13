from fastapi import Depends

from app.database.connection import get_db
from app.schemas.chat_schema import ChatRequest
from app.services import chat_service


def ask(course_id: int, req: ChatRequest, conn=Depends(get_db)):
    return chat_service.ask(conn, course_id, req)
