"""
Entraînement d'un modèle d'anomaly detection (PatchCore / PaDiM) via anomalib.

Usage:
    python -m src.models.train model=patchcore data.category=bottle

TODO:
- Charger la config Hydra (configs/config.yaml)
- Instancier le modèle anomalib selon `cfg.model.name`
- Logger les hyperparamètres + métriques (AUROC, F1) dans MLflow
- Sauvegarder le checkpoint dans outputs/${output_dir}
"""

import hydra
from omegaconf import DictConfig


@hydra.main(version_base=None, config_path="../../configs", config_name="config")
def train(cfg: DictConfig) -> None:
    raise NotImplementedError("TODO: pipeline d'entraînement anomalib + tracking MLflow")


if __name__ == "__main__":
    train()
