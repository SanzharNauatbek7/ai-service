# app/core/config.py

import os
from pydantic import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "AI Advisor Service"

    # API
    MAIN_API_URL: str = os.getenv("MAIN_API_URL", "http://localhost:5000")

    # OpenAI
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")

    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/ai_service"
    )

    # Redis
    REDIS_URL: str = os.getenv(
        "REDIS_URL",
        "redis://localhost:6379/0"
    )

    class Config:
        env_file = ".env"


settings = Settings()