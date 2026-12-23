# DevStash v2

A React + FastAPI rebuild of DevStash. The original Next.js app in `../devstash` is the
reference: read it, never change it.

## Layout

- `api/` — core service: Python 3.12 (uv), FastAPI, pydantic-settings, pytest, ruff, mypy strict.
  Follows the conventions of `../devstash/ai-service`.
- `web/` — Vite, React, TypeScript (strict), Tailwind v4, shadcn/ui, React Router, TanStack Query,
  Vitest. The Vite dev server proxies `/api` to the api, so the browser sees one origin.
- `docker-compose.yml` — runs both: web on http://localhost:5173, api on http://localhost:8080.

## Rules

- I am learning Python. Explain non-obvious code by saying *why*, not *what*.
- Never skip tests. One branch per step. Ask before committing.
- `../devstash/prisma` owns the database schema. This repo never creates or alters tables
  (no migrations, no `CREATE`/`ALTER`/`DROP`, no ORM `create_all`).
- Use only the Neon **development** branch, never production.
- `api` is the core service. An `ai/` service will be added after the core app.

## Commands

api (run in `api/`):
- `uv run --env-file .env uvicorn app.main:app --reload --port 8080` — dev server
- `uv run pytest` · `uv run ruff check .` · `uv run ruff format --check .` · `uv run mypy`

web (run in `web/`):
- `npm run dev` — dev server on :5173 (proxies `/api` to `API_PROXY_TARGET`, default http://localhost:8080)
- `npm test` · `npm run build` · `npm run lint`

Both: `docker compose up --build`
