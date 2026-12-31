"""Load application settings from the environment and the project .env file."""

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Validated settings shared by the API and its startup code."""

    # Resolve .env from the project root regardless of the working directory.
    model_config = SettingsConfigDict(
        env_prefix="APP_",
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    name: str = "WhatsApp API"
    version: str = "1.0.0"
    environment: Literal["development", "test", "production"] = "development"
    api_prefix: str = "/api/v1"
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    reply_delay_seconds: float = Field(default=2.0, ge=0, le=60, allow_inf_nan=False)


# Load settings once when this module is imported.
settings = Settings()
