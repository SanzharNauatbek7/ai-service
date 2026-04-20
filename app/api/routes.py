# app/api/routes.py

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import uuid

from app.models.chat import ChatRequest, ChatResponse
from app.services.ai_agent import AIAgent
from app.services.rag_service import RAGService
from app.db.session import get_db
from app.db import models

router = APIRouter()

rag_service = RAGService()
ai_agent = AIAgent(rag_service=rag_service)


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    chat_id = req.chat_id or str(uuid.uuid4())

    # 🔹 сохраняем чат если новый
    chat_obj = models.Chat(id=chat_id, student_id=req.student_id)
    db.add(chat_obj)
    db.commit()

    # 🔹 сообщение пользователя
    db.add(models.Message(
        chat_id=chat_id,
        role="user",
        content=req.message
    ))
    db.commit()

    # 🔹 AI ответ
    response = ai_agent.process(
        message=req.message,
        student_id=req.student_id,
        chat_id=chat_id
    )

    # 🔹 сохраняем ответ
    db.add(models.Message(
        chat_id=chat_id,
        role="assistant",
        content=response["answer"]
    ))
    db.commit()

    return response


# 🔥 STREAM ENDPOINT
@router.post("/chat/stream")
def chat_stream(req: ChatRequest):

    def generator():
        for chunk in ai_agent.process_stream(
            message=req.message,
            student_id=req.student_id,
            chat_id=req.chat_id
        ):
            yield chunk

    return StreamingResponse(generator(), media_type="text/plain")