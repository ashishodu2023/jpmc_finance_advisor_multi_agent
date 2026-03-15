"""Application settings and environment validation."""
from __future__ import annotations

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

_PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load_env_file() -> None:
    """Load .env if python-dotenv is available."""
    if load_dotenv is not None:
        env_path = _PROJECT_ROOT / ".env"
        if env_path.exists():
            load_dotenv(env_path)


def get_env(key: str, default: str | None = None) -> str | None:
    """Get environment variable; optionally load .env first."""
    value = os.environ.get(key)
    if value is not None:
        return value.strip() or None
    return default


def require_env(key: str) -> str:
    """Return env var value or raise ValueError with clear message."""
    load_env_file()
    value = get_env(key)
    if not value:
        raise ValueError(
            f"Missing required environment variable: {key}. "
            f"Set it in .env or export {key}=..."
        )
    return value


def get_openai_api_key() -> str:
    """Return OpenAI API key for LLM provider."""
    return require_env("OPENAI_API_KEY")


def get_serper_api_key() -> str | None:
    """Return Serper API key for web search; optional."""
    load_env_file()
    return get_env("SERPER_API_KEY")


def is_verbose() -> bool:
    """Whether to run in verbose mode (e.g. from LOG_LEVEL=DEBUG)."""
    load_env_file()
    level = (get_env("LOG_LEVEL") or "").upper()
    return level == "DEBUG" or get_env("VERBOSE", "").lower() in ("1", "true", "yes")
