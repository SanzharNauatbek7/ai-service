# app/core/security.py

from fastapi import Header, HTTPException

API_KEY = "supersecretkey"  # потом вынести в .env


def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Forbidden")