"""FastAPI application entrypoint."""
from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from backend.config import settings
from backend.routers.health import router as health_router
from backend.routers.predict import router as predict_router

app = FastAPI(title="Multi-Domain LLM API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.allowed_origins),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(health_router)
app.include_router(predict_router)


if __name__ == "__main__":
    uvicorn.run("backend.app:app", host=settings.host, port=settings.port, reload=False)
