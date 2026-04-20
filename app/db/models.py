# app/db/models.py

from sqlalchemy import Column, String, Text, Boolean, Integer, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from app.db.session import Base


class Chat(Base):
    __tablename__ = "chats"

    id = Column(String, primary_key=True, index=True)
    student_id = Column(String, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    chat_id = Column(String, ForeignKey("chats.id"))
    role = Column(String)  # user / assistant
    content = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())


class AILog(Base):
    __tablename__ = "ai_logs"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text)
    intent = Column(String)
    escalate = Column(Boolean)
    created_at = Column(TIMESTAMP, server_default=func.now())