from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # No env_file: dev loads it explicitly (`uv run --env-file .env ...`) so tests
    # can never pick up a developer's real secrets by accident.
    # extra="ignore": the same .env may hold variables for other tools (e.g. docker compose).
    model_config = SettingsConfigDict(extra="ignore")

    # Literal, not str: a typo like ENVIRONMENT=prod is a validation error instead of silently
    # running with the wrong behaviour. It surfaces at boot because main.py's lifespan calls
    # get_settings() before the server accepts requests.
    environment: Literal["development", "test", "production"] = "development"


# lru_cache makes this a singleton built on first call, not at import time, so tests can set env
# vars first (see tests/conftest.py) and reset it with get_settings.cache_clear(). In the running
# app that first call is the startup lifespan in main.py. lru_cache does not cache exceptions:
# invalid settings raise again on every call rather than being remembered.
@lru_cache
def get_settings() -> Settings:
    return Settings()
