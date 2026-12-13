from fastapi import APIRouter

from app.controllers import chat_controller
from app.schemas.chat_schema import ChatResponse

router = APIRouter(tags=["Chat"])

router.add_api_route(
    "/courses/{course_id}/chat",
    chat_controller.ask,
    methods=["POST"],
    response_model=ChatResponse,
)
