from fastapi import FastAPI

from app.routes import health

# Every route lives under /api so the Vite proxy (and any production reverse proxy) can forward
# paths unchanged. docs_url/openapi_url move with it, otherwise /docs would sit outside the proxy.
API_PREFIX = "/api"

app = FastAPI(
    title="DevStash v2 API",
    docs_url=f"{API_PREFIX}/docs",
    redoc_url=None,
    openapi_url=f"{API_PREFIX}/openapi.json",
)
app.include_router(health.router, prefix=API_PREFIX)
