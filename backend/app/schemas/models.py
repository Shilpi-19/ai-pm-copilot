"""API request/response models (Pydantic). Separate from DB ORM models."""
from pydantic import BaseModel, Field


class RunRequest(BaseModel):
    idea: str = Field(..., min_length=3, examples=["Build an AI SEO platform"])
    project_id: str | None = None


class RunResponse(BaseModel):
    project_id: str | None = None
    quality_score: float | None = None
    critic_notes: str | None = None
    artifacts: list[dict] = []
