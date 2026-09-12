# Architecture — DefectScope

TODO: insérer un diagramme (Mermaid) montrant :

```mermaid
flowchart LR
    A[Image industrielle] --> B[Preprocessing]
    B --> C[Modèle PatchCore/PaDiM]
    C --> D[Score anomalie + Heatmap]
    D --> E[API FastAPI]
    E --> F[Dashboard Streamlit]
    E --> G[Prometheus / Grafana]
    C --> H[Export ONNX + Quantization]
    H --> I[Benchmark Edge: OpenVINO/TensorRT]
```

## Composants
- **Data** : MVTec AD, versionné avec DVC
- **Training** : anomalib (PatchCore/PaDiM), tracké avec MLflow + Hydra
- **Serving** : FastAPI + ONNX Runtime
- **Edge** : export ONNX quantized, benchmark OpenVINO/TensorRT
- **Monitoring** : Prometheus/Grafana (API), Evidently AI (drift modèle)
- **Interface** : dashboard Streamlit
