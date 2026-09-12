"""
Preprocessing des images pour l'entraînement / l'inférence.

TODO:
- Resize / normalisation cohérente avec le backbone choisi
- Data augmentation légère (uniquement sur les images "normales" à l'entraînement)
- Fonction unique réutilisée par train.py ET l'API d'inférence (éviter le train/serve skew)
"""

from typing import Any


def build_transform(image_size: int = 256) -> Any:
    raise NotImplementedError("TODO: pipeline torchvision.transforms partagé train/inférence")
