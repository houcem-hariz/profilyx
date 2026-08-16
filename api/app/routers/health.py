from fastapi import APIRouter

from app.config import get_settings
from app.db import check_db

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    settings = get_settings()
    db_ok = check_db()
    return {
        "status": "ok" if db_ok else "degraded",
        "version": settings.api_version,
        "database": "up" if db_ok else "down",
    }
