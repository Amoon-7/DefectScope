"""
Chargement du modèle exporté (ONNX) et logique d'inférence.

TODO:
- Charger le modèle ONNX (onnxruntime.InferenceSession) au démarrage de l'API
- Appliquer le même preprocessing que src/data/preprocessing.py
- Retourner score d'anomalie + heatmap de localisation
- Exposer une fonction `predict(image: np.ndarray) -> PredictionResponse`
"""

from src.api.schemas import PredictionResponse


def load_model(model_path: str):
    raise NotImplementedError("TODO: charger la session ONNX Runtime / OpenVINO")


def predict(image_bytes: bytes) -> PredictionResponse:
    raise NotImplementedError("TODO: preprocessing + inférence + heatmap")
