"""Check the message and health endpoints through the FastAPI test client."""

from fastapi.testclient import TestClient
from app.core.config import settings
from main import app

client = TestClient(app)


def test_hello():
    """A greeting should produce a hello reply."""
    response = client.post("/api/v1/messages/incoming", json={"text": " Hello "})
    assert response.status_code == 200
    assert response.json() == {"reply": "hello", "delay_seconds": settings.reply_delay_seconds}


def test_unknown_message():
    """Messages without a matching rule should receive no reply."""
    response = client.post("/api/v1/messages/incoming", json={"text": "good morning"})
    assert response.json() == {"reply": None, "delay_seconds": settings.reply_delay_seconds}


def test_validation():
    """Reject an empty message."""
    response = client.post("/api/v1/messages/incoming", json={"text": ""})
    assert response.status_code == 422


def test_health():
    """Report that the API is running."""
    assert client.get("/api/v1/health").json() == {"status": "ok"}
