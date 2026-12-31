"""Collect the routes exposed by version one of the API."""

from fastapi import APIRouter

from app.modules.messages.router import router as messages_router

router = APIRouter()
# Register the message endpoints with this API version.
router.include_router(messages_router)


@router.get("/health")
def health():
    """Confirm that the API is running."""
    return {"status": "ok"}


