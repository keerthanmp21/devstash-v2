from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # No env_file: dev loads it explicitly (`uv run --env-file .env ...`) so tests
    # can never pick up a developer's real secrets by accident.
    # extra="ignore": the same .env may hold variables for other tools (e.g. docker compose).
    model_config = SettingsConfigDict(extra="ignore")

    # Literal, not str: a typo like ENVIRONMENT=prod fails at boot instead of silently
    # running with the wrong behaviour.
    environment: Literal["development", "test", "production"] = "development"


# lru_cache makes this a lazy singleton: the environment is read once, on first use, not at
# import time. Tests set env vars before that first call (see tests/conftest.py).
@lru_cache
def get_settings() -> Settings:
    return Settings()
