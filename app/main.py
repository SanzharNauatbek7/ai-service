# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.db.session import Base, engine

app = FastAPI(title="AI Advisor Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔹 создаем таблицы (авто)
Base.metadata.create_all(bind=engine)

# 🔹 подключаем роуты
app.include_router(router, prefix="/api")


@app.get("/")
def health():
    return {"status": "ok"}