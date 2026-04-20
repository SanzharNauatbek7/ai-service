# app/utils/intent.py

from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def detect_intent(message: str):
    """
    Гибрид:
    1. Быстрые правила (дешево)
    2. Если не уверены → LLM
    """

    m = message.lower()

    # 🔹 FAST RULES (90% случаев)
    if any(x in m for x in ["когда", "где", "во сколько"]):
        return "schedule"

    if any(x in m for x in ["можно ли", "правила", "пересдача"]):
        return "rules"

    if any(x in m for x in ["что делать", "пропустил", "опоздал"]):
        return "mixed"

    # 🔥 FALLBACK → LLM
    return detect_intent_llm(message)


def detect_intent_llm(message: str):
    prompt = f"""
    Определи интент сообщения.

    Варианты:
    - schedule (расписание, дедлайны, время)
    - rules (правила, ограничения)
    - mixed (проблемы, пропуски, что делать)
    - unknown

    Сообщение: "{message}"

    Ответь строго одним словом из списка.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {"role": "system", "content": "Ты классификатор интентов."},
                {"role": "user", "content": prompt}
            ]
        )

        intent = response.choices[0].message.content.strip().lower()

        if intent not in ["schedule", "rules", "mixed", "unknown"]:
            return "unknown"

        return intent

    except Exception:
        return "unknown"