"""
API FastAPI pour DefectScope.

Endpoints prévus:
- GET  /health           -> statut de l'API + version du modèle
- POST /predict          -> upload d'une image, retourne le score d'anomalie + heatmap
- GET  /metrics          -> métriques Prometheus (latence, nb requêtes, taux de défauts)

Lancer en local:
    uvicorn src.api.main:app --reload --port 8000
"""

from fastapi import FastAPI, File, UploadFile
from prometheus_client import Counter, Histogram, make_asgi_app

from src.api.schemas import HealthResponse, PredictionResponse

app = FastAPI(title="DefectScope API", version="0.1.0")

# --- Prometheus ---
REQUEST_COUNT = Counter("defectscope_requests_total", "Nombre total de requêtes /predict")
INFERENCE_LATENCY = Histogram("defectscope_inference_latency_seconds", "Latence d'inférence")
app.mount("/metrics", make_asgi_app())


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    # TODO: remonter la vraie version du modèle chargé (via MLflow model registry)
    return HealthResponse(status="ok", model_name="patchcore", model_version="0.1.0")


@app.post("/predict", response_model=PredictionResponse)
async def predict_endpoint(file: UploadFile = File(...)) -> PredictionResponse:
    REQUEST_COUNT.inc()
    # TODO: appeler src.api.inference.predict(await file.read())
    raise NotImplementedError("TODO: brancher l'inférence réelle")
