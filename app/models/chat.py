# app/models/chat.py

from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    student_id: str | None = None
    chat_id: str | None = None


class ChatResponse(BaseModel):
    answer: str
    escalate: bool