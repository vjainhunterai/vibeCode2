"""Application settings powered by pydantic-settings."""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Central configuration loaded from environment variables and .env files."""

    model_config = {"env_prefix": "VIBECODE_", "env_file": ".env", "extra": "ignore"}

    # General
    app_name: str = "vibecode"
    debug: bool = False
    log_level: str = "INFO"

    # Agent defaults
    agent_max_steps: int = Field(default=20, ge=1, le=200)
    agent_timeout_seconds: float = Field(default=120.0, gt=0)

    # API / LLM
    api_base_url: str = ""
    api_key: str = ""
    default_model: str = "claude-sonnet-4-20250514"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached singleton of the application settings."""
    return Settings()
