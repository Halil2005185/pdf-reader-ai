import json
import time

from google import genai
from google.genai import types

from app.config.settings import (
    EMBED_DIM,
    GEMINI_API_KEY,
    GEMINI_CHAT_MODEL,
    GEMINI_EMBED_MODEL,
)

_client: genai.Client | None = None
EMBED_BATCH = 50


def get_client() -> genai.Client:
    global _client
    if _client is None:
        if not GEMINI_API_KEY:
            raise RuntimeError("GEMINI_API_KEY is missing in .env")
        _client = genai.Client(api_key=GEMINI_API_KEY)
    return _client


def _with_retry(fn, attempts: int = 4):
    """Retry on rate limits / temporary errors (free tier hits these often)."""
    for i in range(attempts):
        try:
            return fn()
        except Exception:
            if i == attempts - 1:
                raise
            time.sleep(2 ** (i + 1))


def _embed(texts: list[str], task_type: str) -> list[list[float]]:
    client = get_client()
    vectors: list[list[float]] = []
    for start in range(0, len(texts), EMBED_BATCH):
        batch = texts[start : start + EMBED_BATCH]
        result = _with_retry(
            lambda: client.models.embed_content(
                model=GEMINI_EMBED_MODEL,
                contents=batch,
                config=types.EmbedContentConfig(
                    task_type=task_type, output_dimensionality=EMBED_DIM
                ),
            )
        )
        vectors.extend(e.values for e in result.embeddings)
    return vectors


def embed_documents(texts: list[str]) -> list[list[float]]:
    return _embed(texts, "RETRIEVAL_DOCUMENT")


def embed_query(text: str) -> list[float]:
    return _embed([text], "RETRIEVAL_QUERY")[0]


def generate(prompt: str, system: str | None = None) -> str:
    client = get_client()
    result = _with_retry(
        lambda: client.models.generate_content(
            model=GEMINI_CHAT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system),
        )
    )
    return result.text or ""


def generate_json(prompt: str, system: str | None = None):
    client = get_client()
    result = _with_retry(
        lambda: client.models.generate_content(
            model=GEMINI_CHAT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system, response_mime_type="application/json"
            ),
        )
    )
    return json.loads(result.text or "null")
