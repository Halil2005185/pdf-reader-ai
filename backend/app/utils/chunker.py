import re

from app.config.settings import CHUNK_OVERLAP, CHUNK_SIZE


def _clean(text: str) -> str:
    text = text.replace("\x00", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Split text into overlapping chunks, preferring to cut at paragraph/sentence ends."""
    text = _clean(text)
    if len(text) <= size:
        return [text] if text else []

    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            window = text[start:end]
            cut = max(window.rfind("\n\n"), window.rfind(". "), window.rfind("\n"))
            if cut > size // 2:
                end = start + cut + 1
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        next_start = max(end - overlap, start + 1)
        space = text.find(" ", next_start, end)
        start = space + 1 if space != -1 else next_start
    return chunks


def chunk_pages(pages: list[tuple[int, str]]) -> list[dict]:
    """Chunk each page separately so every chunk keeps its page number."""
    result = []
    for page_number, text in pages:
        for piece in split_text(text):
            result.append({"page_number": page_number, "content": piece})
    for i, c in enumerate(result):
        c["chunk_index"] = i
    return result
