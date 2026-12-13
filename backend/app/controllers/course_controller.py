from fastapi import Depends
from app.database.connection import get_db
from app.schemas.course_schema import CourseCreate
from app.services import course_service


def create_course(data: CourseCreate, conn=Depends(get_db)):
    return course_service.create_course(conn, data.name)


def get_courses(conn=Depends(get_db)):
    return course_service.get_all_courses(conn)


def delete_course(course_id: int, conn=Depends(get_db)):
    course_service.delete_course(conn, course_id)
