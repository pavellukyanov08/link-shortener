import logging
from fastapi import HTTPException, APIRouter
from fastapi.responses import RedirectResponse

from app.config import settings
from app.db import get_connection
from app.schemas import ShortenRequest, ShortenResponse
from app.utils import generate_unique_code


router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/shorten", response_model=ShortenResponse)
def get_shorten_url(data: ShortenRequest):
    try:
        code = generate_unique_code()
        
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO links (code, url) VALUES (?, ?)",
                (code, str(data.url)),
            )
            conn.commit()
            logger.info("Created short url %s -> %s", code, data.url)
            return {"short_url": f"{settings.base_url}/{code}"}
    except Exception as e:
        logger.error("Database error: %s", e)
        raise HTTPException(status_code=500, detail="Failed to save URL")


@router.get("/{code}")
def redirect(code: str):
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT url FROM links WHERE code = ?",
            (code,)
        )
        row = cur.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="URL not found")

    original_url = row[0]
    logger.info("Redirect %s -> %s", code, original_url)

    return RedirectResponse(
        url=original_url,
        status_code=307
    )


@router.get("/admin/health")
def health_check():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")
        
        return {
            "status": "healthy",
            "database": "connected",
            "version": "0.1.0"
        }
    except Exception as e:
        logger.error("Health check failed: %s", e)
        raise HTTPException(status_code=503, detail="Service unhealthy")