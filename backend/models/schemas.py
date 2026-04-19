"""API request/response schemas."""
from __future__ import annotations

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=5000)
    domain: str = Field(min_length=2, max_length=64)


class PredictResponse(BaseModel):
    model: str
    backend: str
    domain: str
    response: str


class HealthResponse(BaseModel):
    status: str
