from typing import Annotated, Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.config import Settings, get_settings

router = APIRouter()


# A response model, not a bare dict: FastAPI validates the output against it and documents it
# in /api/docs, and the web app's TypeScript type mirrors this shape.
class Health(BaseModel):
    status: Literal["ok"]
    environment: str


# Liveness probe for Docker and the web app. It deliberately touches no dependencies (DB, other
# services) so a slow database can't make the service look dead and trigger restarts.
@router.get("/healthz")
def healthz(settings: Annotated[Settings, Depends(get_settings)]) -> Health:
    # Settings arrive through Depends rather than a global, so a test can swap them with
    # app.dependency_overrides without touching environment variables.
    return Health(status="ok", environment=settings.environment)
