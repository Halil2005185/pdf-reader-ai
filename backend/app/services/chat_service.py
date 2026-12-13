from fastapi import HTTPException

from app.ai import gemini_client
from app.config.settings import TOP_K
from app.repositories import chunk_repository
from app.schemas.chat_schema import ChatRequest
from app.services.course_service import ensure_course_exists

SYSTEM_PROMPT = """You are a study assistant for a university student.
Answer ONLY using the context excerpts from the student's lecture PDFs.
Rules:
- After each fact, cite its source like [1] or [2] using the excerpt numbers.
- If the context does not contain the answer, say you could not find it in the uploaded files.
- Answer in the same language as the question (Arabic, Turkish or English), even if the PDFs are in another language.
- Be clear and concise. Use short lists when helpful."""


def _build_prompt(question: str, rows, history) -> str:
    context = "\n\n".join(
        f"[{i}] ({filename}, page {page})\n{content}"
        for i, (_, filename, page, content, _) in enumerate(rows, start=1)
    )
    past = "\n".join(f"{m.role}: {m.content}" for m in history[-6:])
    return (
        f"Context excerpts:\n{context}\n\n"
        + (f"Previous conversation:\n{past}\n\n" if past else "")
        + f"Question: {question}"
    )


def ask(conn, course_id: int, req: ChatRequest):
    ensure_course_exists(conn, course_id)

    query_vec = gemini_client.embed_query(req.question)
    rows = chunk_repository.search(conn, course_id, query_vec, TOP_K, req.document_ids)
    if not rows:
        raise HTTPException(
            status_code=400,
            detail="No processed PDFs in this course yet. Upload a PDF and wait until it is ready.",
        )

    answer = gemini_client.generate(_build_prompt(req.question, rows, req.history), SYSTEM_PROMPT)

    sources = [
        {
            "document_id": doc_id,
            "filename": filename,
            "page_number": page,
            "snippet": content[:300],
        }
        for doc_id, filename, page, content, _ in rows
    ]
    return {"answer": answer, "sources": sources}
