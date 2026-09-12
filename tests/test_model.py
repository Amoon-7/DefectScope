"""Tests du pipeline d'entraînement / d'export ONNX."""

import pytest


@pytest.mark.skip(reason="TODO: implémenter une fois l'entraînement en place")
def test_onnx_output_matches_pytorch():
    """Vérifie que l'export ONNX donne des scores proches du modèle PyTorch d'origine."""
    pass
