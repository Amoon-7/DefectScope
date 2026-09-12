"""Schémas Pydantic pour l'API d'inférence."""

from pydantic import BaseModel


class PredictionResponse(BaseModel):
    anomaly_score: float
    is_defective: bool
    threshold: float
    heatmap_base64: str | None = None
    inference_time_ms: float


class HealthResponse(BaseModel):
    status: str
    model_name: str
    model_version: str
