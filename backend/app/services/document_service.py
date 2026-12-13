import logging
import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile

from app.ai import gemini_client
from app.config.settings import MAX_UPLOAD_MB, UPLOAD_DIR
from app.database.connection import connect
from app.repositories import chunk_repository, document_repository
from app.services.course_service import ensure_course_exists
from app.utils.chunker import chunk_pages
from app.utils.pdf_parser import count_pages, extract_pages

log = logging.getLogger(__name__)


def _to_dict(row):
    return {
        "id": row[0],
        "course_id": row[1],
        "filename": row[2],
        "status": row[3],
        "error": row[4],
        "pages_count": row[5],
        "created_at": row[6],
    }


async def save_upload(conn, course_id: int, file: UploadFile):
    ensure_course_exists(conn, course_id)

    filename = Path(file.filename or "document.pdf").name
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    data = await file.read()
    if not data.startswith(b"%PDF"):
        raise HTTPException(status_code=400, detail="This file is not a valid PDF")
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"File is larger than {MAX_UPLOAD_MB} MB")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored = UPLOAD_DIR / f"{uuid.uuid4().hex}.pdf"
    stored.write_bytes(data)

    row = document_repository.create_document(conn, course_id, filename, str(stored))
    return _to_dict(row)


def process_document(document_id: int):
    """Background job: PDF -> pages -> chunks -> embeddings -> database."""
    with connect() as conn:
        path = document_repository.get_storage_path(conn, document_id)
        if not path:
            return
        try:
            pages_count = count_pages(path)
            pages = extract_pages(path)
            if not pages:
                raise ValueError("No text found. The PDF may be scanned images.")

            chunks = chunk_pages(pages)
            embeddings = gemini_client.embed_documents([c["content"] for c in chunks])
            chunk_repository.insert_chunks(conn, document_id, chunks, embeddings)
            document_repository.set_status(conn, document_id, "ready", pages_count=pages_count)
            conn.commit()
        except Exception as e:  # keep the error so the UI can show it
            conn.rollback()
            log.exception("Processing document %s failed", document_id)
            document_repository.set_status(conn, document_id, "failed", error=str(e)[:500])
            conn.commit()


def list_documents(conn, course_id: int):
    ensure_course_exists(conn, course_id)
    return [_to_dict(r) for r in document_repository.get_documents_by_course(conn, course_id)]


def get_document(conn, document_id: int):
    row = document_repository.get_document(conn, document_id)
    if not row:
        raise HTTPException(status_code=404, detail="Document not found")
    return _to_dict(row)


def get_file_path(conn, document_id: int) -> str:
    path = document_repository.get_storage_path(conn, document_id)
    if not path or not Path(path).exists():
        raise HTTPException(status_code=404, detail="File not found")
    return path


def delete_document(conn, document_id: int):
    row = document_repository.delete_document(conn, document_id)
    if not row:
        raise HTTPException(status_code=404, detail="Document not found")
    Path(row[0]).unlink(missing_ok=True)


def remove_files_for_course(conn, course_id: int):
    rows = conn.execute(
        "SELECT storage_path FROM documents WHERE course_id = %s", (course_id,)
    ).fetchall()
    for (path,) in rows:
        Path(path).unlink(missing_ok=True)
