#!/usr/bin/env bash
set -euo pipefail
# TODO: benchmark latence PyTorch vs ONNX vs ONNX quantized vs OpenVINO
python -m src.models.export_onnx
