# syntax=docker/dockerfile:1.7
#
# Build context is api/ (see ../docker-compose.yml):
#   docker build -t devstash-api api                         # runtime image
#   docker build --target test -t devstash-api-test api      # tests in the image
#   docker run --rm devstash-api-test

# ─── base: locked runtime dependencies + app code ─────────────────────────────
FROM python:3.12-slim AS base

# uv from its official image, pinned to the version that wrote uv.lock.
COPY --from=ghcr.io/astral-sh/uv:0.13.6 /uv /usr/local/bin/uv

# Bytecode compiled at build time (faster cold start); copy, not hardlink, across the cache
# mount; never download a different Python than the image's.
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# Dependencies before code: editing app/ doesn't reinstall packages. --frozen fails the build
# if uv.lock is out of date instead of silently resolving new versions.
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-install-project

COPY app ./app

# ─── test: base + dev tools + tests. Never deployed. ─────────────────────────
FROM base AS test
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project
COPY tests ./tests
CMD ["pytest", "-q"]

# ─── runtime: the deployed image (default target, so it must stay last) ──────
FROM base AS runtime

# A fixed numeric uid: some hosts refuse to run images as root, and a numeric USER lets them
# verify that without reading /etc/passwd.
RUN useradd --system --uid 10001 --no-create-home --shell /usr/sbin/nologin app
USER 10001

# Safe default for a deployed image; docker compose overrides it from api/.env for dev.
ENV ENVIRONMENT=production

# 8080, not 8000: 8000 is taken by another container on the dev machine.
EXPOSE 8080

# slim has no curl; the standard library is enough. Uses $PORT like the server below.
HEALTHCHECK --interval=10s --timeout=3s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import os, urllib.request; urllib.request.urlopen(f\"http://127.0.0.1:{os.environ.get('PORT', '8080')}/api/healthz\", timeout=2)"]

# exec makes uvicorn PID 1 so SIGTERM (docker stop) shuts it down gracefully instead of after
# a 10s kill timeout.
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8080}"]
