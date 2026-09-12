"""
Évaluation du modèle entraîné sur le split de test MVTec AD.

TODO:
- Charger un checkpoint
- Calculer AUROC image-level + pixel-level, F1, IoU sur les masques de défauts
- Logger les métriques + visualisations (heatmaps) dans MLflow
"""


def evaluate(checkpoint_path: str) -> dict:
    raise NotImplementedError("TODO: calcul des métriques + heatmaps de comparaison")
