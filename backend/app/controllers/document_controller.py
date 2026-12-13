from fastapi import BackgroundTasks, Depends, File, UploadFile
from fastapi.responses import FileResponse

from app.database.connection import get_db
from app.services import document_service


async def upload_document(
    course_id: int,
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    conn=Depends(get_db),
):
    doc = await document_service.save_upload(conn, course_id, file)
    conn.commit()  # make sure the row exists before the background job starts
    background_tasks.add_task(document_service.process_document, doc["id"])
    return doc


def list_documents(course_id: int, conn=Depends(get_db)):
    return document_service.list_documents(conn, course_id)


def get_document(document_id: int, conn=Depends(get_db)):
    return document_service.get_document(conn, document_id)


def get_document_file(document_id: int, conn=Depends(get_db)):
    path = document_service.get_file_path(conn, document_id)
    return FileResponse(path, media_type="application/pdf")


def delete_document(document_id: int, conn=Depends(get_db)):
    document_service.delete_document(conn, document_id)
