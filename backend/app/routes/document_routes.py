from fastapi import APIRouter

from app.controllers import document_controller
from app.schemas.document_schema import DocumentOut

router = APIRouter(tags=["Documents"])

router.add_api_route(
    "/courses/{course_id}/documents",
    document_controller.upload_document,
    methods=["POST"],
    response_model=DocumentOut,
    status_code=201,
)

router.add_api_route(
    "/courses/{course_id}/documents",
    document_controller.list_documents,
    methods=["GET"],
    response_model=list[DocumentOut],
)

router.add_api_route(
    "/documents/{document_id}",
    document_controller.get_document,
    methods=["GET"],
    response_model=DocumentOut,
)

router.add_api_route(
    "/documents/{document_id}/file",
    document_controller.get_document_file,
    methods=["GET"],
)

router.add_api_route(
    "/documents/{document_id}",
    document_controller.delete_document,
    methods=["DELETE"],
    status_code=204,
)
