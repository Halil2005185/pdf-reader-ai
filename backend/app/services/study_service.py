from fastapi import HTTPException

from app.ai import gemini_client
from app.repositories import chunk_repository
from app.services.document_service import get_document


def _ready_text(conn, document_id: int) -> str:
    doc = get_document(conn, document_id)
    if doc["status"] != "ready":
        raise HTTPException(status_code=400, detail="Document is not ready yet")
    text = chunk_repository.get_document_text(conn, document_id)
    if not text:
        raise HTTPException(status_code=400, detail="Document has no text")
    return text


def summarize(conn, document_id: int):
    text = _ready_text(conn, document_id)
    summary = gemini_client.generate(
        f"Lecture content:\n{text}",
        system=(
            "Summarize this lecture for exam revision. Use a short intro, then the key "
            "concepts as bullet points with brief explanations, then important terms. "
            "Mention page numbers like (p. 3). Write in the same language as the lecture."
        ),
    )
    return {"document_id": document_id, "summary": summary}


def make_quiz(conn, document_id: int, count: int):
    text = _ready_text(conn, document_id)
    data = gemini_client.generate_json(
        f"Lecture content:\n{text}",
        system=(
            f"Create {count} multiple-choice exam questions from this lecture. "
            "Return JSON: {\"questions\": [{\"question\": str, \"options\": [4 strings], "
            "\"answer_index\": int (0-3), \"explanation\": str, \"page_number\": int}]}. "
            "Write in the same language as the lecture."
        ),
    )
    questions = data.get("questions", []) if isinstance(data, dict) else []
    return {"document_id": document_id, "questions": questions}
