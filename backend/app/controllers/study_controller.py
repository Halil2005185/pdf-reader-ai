from fastapi import Depends

from app.database.connection import get_db
from app.schemas.study_schema import QuizRequest
from app.services import study_service


def summarize(document_id: int, conn=Depends(get_db)):
    return study_service.summarize(conn, document_id)


def make_quiz(document_id: int, req: QuizRequest, conn=Depends(get_db)):
    return study_service.make_quiz(conn, document_id, req.count)
