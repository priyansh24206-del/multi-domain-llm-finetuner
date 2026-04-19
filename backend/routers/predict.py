"""Prediction router."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException

from backend.models.schemas import PredictRequest, PredictResponse
from src.inference.pipeline import InferencePipeline

router = APIRouter(prefix="/predict", tags=["predict"])
_pipeline: InferencePipeline | None = None


def get_pipeline() -> InferencePipeline:
    global _pipeline
    if _pipeline is None:
        _pipeline = InferencePipeline(model_name="meta-llama/Llama-2-7b-hf")
    return _pipeline


@router.post("", response_model=PredictResponse)
def predict(payload: PredictRequest) -> PredictResponse:
    try:
        result = get_pipeline().run(payload.prompt, payload.domain)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return PredictResponse(**result)
