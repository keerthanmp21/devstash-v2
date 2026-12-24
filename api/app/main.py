from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.routes import health

# Every route lives under /api so the Vite proxy (and any production reverse proxy) can forward
# paths unchanged. docs_url/openapi_url move with it, otherwise /docs would sit outside the proxy.
API_PREFIX = "/api"


# Code before `yield` runs once at startup, before uvicorn accepts any request; code after it
# would run at shutdown. @asynccontextmanager turns this generator into the object FastAPI's
# `lifespan=` expects.
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Fail fast: build Settings now, so invalid config (e.g. ENVIRONMENT=prod) raises here and
    # uvicorn exits, instead of every request returning 500. Because get_settings is cached,
    # this is also the instance every request's Depends(get_settings) receives.
    get_settings()
    yield


app = FastAPI(
    title="DevStash v2 API",
    docs_url=f"{API_PREFIX}/docs",
    redoc_url=None,
    openapi_url=f"{API_PREFIX}/openapi.json",
    lifespan=lifespan,
)
app.include_router(health.router, prefix=API_PREFIX)
