from pydantic import BaseModel, Field


class SummaryOut(BaseModel):
    document_id: int
    summary: str


class QuizRequest(BaseModel):
    count: int = Field(default=5, ge=1, le=15)


class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    answer_index: int
    explanation: str
    page_number: int | None = None


class QuizOut(BaseModel):
    document_id: int
    questions: list[QuizQuestion]
