import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    APP_NAME: str = "AI Advisor Service"

    MAIN_API_URL: str = "http://localhost:5000"
    OPENAI_API_KEY: str
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/ai_service"
    REDIS_URL: str = "redis://localhost:6379/0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()