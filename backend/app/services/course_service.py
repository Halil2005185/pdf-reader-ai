from fastapi import HTTPException
from app.repositories import course_repository


def _to_dict(row):
    return {"id": row[0], "name": row[1], "created_at": row[2]}


def create_course(conn, name: str):
    name = name.strip()

    if not name:
        raise HTTPException(status_code=400, detail="Course name cannot be empty")
    row = course_repository.create_course(conn, name)
    return _to_dict(row)

def get_all_courses(conn):
    rows = course_repository.get_all_courses(conn)
    return [_to_dict(r) for r in rows]

def ensure_course_exists(conn, course_id: int):
    if not course_repository.get_course(conn, course_id):
        raise HTTPException(status_code=404, detail="Course not found")


def delete_course(conn, course_id: int):
    from app.services.document_service import remove_files_for_course

    ensure_course_exists(conn, course_id)
    remove_files_for_course(conn, course_id)
    course_repository.delete_course(conn, course_id)
