"""Define the request and response formats for the message endpoint."""

from pydantic import BaseModel, Field


class IncomingMessage(BaseModel):
    """Text received from the WhatsApp bridge."""

    text: str = Field(min_length=1, max_length=4096)


class MessageResponse(BaseModel):
    """The reply to send, or None when no response is needed."""

    reply: str | None
    delay_seconds: float = Field(ge=0, le=60)
