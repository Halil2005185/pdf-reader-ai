from fastapi import APIRouter

from app.controllers import study_controller
from app.schemas.study_schema import QuizOut, SummaryOut

router = APIRouter(tags=["Study tools"])

router.add_api_route(
    "/documents/{document_id}/summary",
    study_controller.summarize,
    methods=["POST"],
    response_model=SummaryOut,
)

router.add_api_route(
    "/documents/{document_id}/quiz",
    study_controller.make_quiz,
    methods=["POST"],
    response_model=QuizOut,
)
