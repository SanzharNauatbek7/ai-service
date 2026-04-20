# app/services/scheduler_client.py

import requests
from app.core.config import settings


class SchedulerClient:
    def get_student_schedule(self, student_id: str):
        try:
            response = requests.get(
                f"{settings.MAIN_API_URL}/schedule/student/{student_id}",
                timeout=5
            )
            response.raise_for_status()
            return response.json()
        except Exception:
            return None