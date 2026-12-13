import pymupdf


def extract_pages(path: str) -> list[tuple[int, str]]:
    """Return [(page_number, text), ...] with 1-based page numbers."""
    pages = []
    with pymupdf.open(path) as doc:
        for i, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append((i, text))
    return pages


def count_pages(path: str) -> int:
    with pymupdf.open(path) as doc:
        return doc.page_count
