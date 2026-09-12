"""
Export du modèle PyTorch vers ONNX, puis quantization INT8.

TODO:
- torch.onnx.export du modèle entraîné
- Vérifier la parité des sorties PyTorch vs ONNX (tolérance numérique)
- Quantization dynamique/statique INT8 (onnxruntime.quantization)
- Benchmark latence : PyTorch (CPU/GPU) vs ONNX vs ONNX quantized vs OpenVINO
- Sauver les résultats du benchmark dans docs/benchmark_edge.md
"""


def export_to_onnx(checkpoint_path: str, output_path: str) -> None:
    raise NotImplementedError("TODO: export + quantization + benchmark")
