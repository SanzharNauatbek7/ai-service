# app/models/logs.py

from pydantic import BaseModel


class LogCreate(BaseModel):
    question: str
    intent: str
    escalate: bool