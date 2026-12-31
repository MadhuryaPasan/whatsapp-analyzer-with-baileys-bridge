"""Expose the message handling endpoint."""

from fastapi import APIRouter

from app.core.config import settings
from app.modules.messages.schemas import IncomingMessage, MessageResponse
from app.modules.messages.service import get_reply

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("/incoming", response_model=MessageResponse)
def incoming_message(message: IncomingMessage) -> MessageResponse:
    """Return the reply for a message sent by the bridge."""
    return MessageResponse(reply=get_reply(message.text), delay_seconds=settings.reply_delay_seconds)
