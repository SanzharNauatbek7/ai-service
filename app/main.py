# app/main.py

from fastapi import FastAPI
from app.api.routes import router
from app.db.session import Base, engine

app = FastAPI(title="AI Advisor Service")

# 🔹 создаем таблицы (авто)
Base.metadata.create_all(bind=engine)

# 🔹 подключаем роуты
app.include_router(router, prefix="/api")


@app.get("/")
def health():
    return {"status": "ok"}