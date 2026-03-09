"""Tests for configuration / settings."""

from __future__ import annotations

from vibecode.config.settings import Settings


def test_default_settings() -> None:
    settings = Settings()
    assert settings.app_name == "vibecode"
    assert settings.debug is False
    assert settings.agent_max_steps == 20


def test_settings_from_env(monkeypatch: object) -> None:
    import os

    os.environ["VIBECODE_DEBUG"] = "true"
    os.environ["VIBECODE_AGENT_MAX_STEPS"] = "50"
    try:
        settings = Settings()
        assert settings.debug is True
        assert settings.agent_max_steps == 50
    finally:
        os.environ.pop("VIBECODE_DEBUG", None)
        os.environ.pop("VIBECODE_AGENT_MAX_STEPS", None)
