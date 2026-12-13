from fastapi import APIRouter
from app.controllers import course_controller
from app.schemas.course_schema import CourseOut

router = APIRouter(prefix="/courses", tags=["Courses"])


router.add_api_route(
    "",
    course_controller.create_course,
    methods=["POST"],
    response_model=CourseOut,
    status_code=201,
)

router.add_api_route(
    "",
    course_controller.get_courses,
    methods=["GET"],
    response_model=list[CourseOut],
)

router.add_api_route(
    "/{course_id}",
    course_controller.delete_course,
    methods=["DELETE"],
    status_code=204,
)
