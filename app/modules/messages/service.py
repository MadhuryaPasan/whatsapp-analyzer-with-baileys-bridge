"""Decide how the application responds to incoming messages."""


def get_reply(text: str) -> str | None:
    """Return hello for a matching greeting and ignore other messages."""
    # Ignore surrounding spaces and capitalization when matching greetings.
    if text.strip().casefold() == "hello":
        return "hello"
    return None
