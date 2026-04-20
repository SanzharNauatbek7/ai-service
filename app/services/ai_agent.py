# app/services/ai_agent.py

from app.utils.prompts import build_prompt
from app.utils.intent import detect_intent
from app.services.scheduler_client import SchedulerClient
import os


from app.core.config import settings

class AIAgent:
    def __init__(self, rag_service):
        self.rag = rag_service
        self.scheduler = SchedulerClient()
        self.openai_api_key = settings.OPENAI_API_KEY

    # -----------------------
    # 🔹 MAIN PIPELINE
    # -----------------------
    def process(self, message: str, student_id=None, chat_id=None):
        intent = detect_intent(message)

        if self._should_escalate(message):
            return self._escalation()

        context = None
        data = None

        # 🔹 Получаем данные
        if intent in ["schedule", "mixed"] and student_id:
            data = self.scheduler.get_student_schedule(student_id)

        # 🔹 RAG
        if intent in ["rules", "mixed"]:
            context = self.rag.search(message)

        # 🔹 Генерация
        prompt = build_prompt(
            question=message,
            context=context,
            data=data
        )

        answer = self._call_llm(prompt)

        return {
            "answer": answer,
            "escalate": False
        }

    # -----------------------
    # 🔹 STREAM PIPELINE
    # -----------------------
    def process_stream(self, message: str, student_id=None, chat_id=None):
        intent = detect_intent(message)

        if self._should_escalate(message):
            yield "Ваш вопрос требует рассмотрения эдвайзером."
            return

        context = None
        data = None

        if intent in ["schedule", "mixed"] and student_id:
            data = self.scheduler.get_student_schedule(student_id)

        if intent in ["rules", "mixed"]:
            context = self.rag.search(message)

        prompt = build_prompt(
            question=message,
            context=context,
            data=data
        )

        # 🔥 стримим ответ
        for chunk in self.stream_response(prompt):
            yield chunk

    # -----------------------
    # 🔹 STREAM LLM
    # -----------------------
    def stream_response(self, prompt: str):
        from openai import OpenAI

        client = OpenAI(api_key=self.openai_api_key)

        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Ты помощник университета"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            stream=True
        )

        for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    # -----------------------
    # 🔹 ESCALATION
    # -----------------------
    def _should_escalate(self, message):
        triggers = [
            "жалоба",
            "несправедливо",
            "не допустили",
            "ошибка",
            "справка"
        ]
        return any(t in message.lower() for t in triggers)

    def _escalation(self):
        return {
            "answer": "Ваш вопрос требует рассмотрения эдвайзером. Пожалуйста, обратитесь в деканат.",
            "escalate": True
        }

    # -----------------------
    # 🔹 LLM CALL
    # -----------------------
    def _call_llm(self, prompt: str):
        from openai import OpenAI

        client = OpenAI(api_key=self.openai_api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Ты помощник университета"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )

        return response.choices[0].message.content