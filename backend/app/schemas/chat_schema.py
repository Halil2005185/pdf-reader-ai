from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str  # "user" | "assistant"
    content: str


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    history: list[ChatMessage] = []
    document_ids: list[int] | None = None  # limit search to these docs (optional)


class Source(BaseModel):
    document_id: int
    filename: str
    page_number: int
    snippet: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
