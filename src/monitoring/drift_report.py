"""
Génération de rapports de drift avec Evidently AI.

TODO:
- Comparer la distribution des scores d'anomalie (référence vs production simulée)
- Générer un rapport HTML avec evidently.report.Report
- Idée bonus: simuler un flux de production en rejouant des images MVTec au fil du temps
  et déclencher une alerte si le drift dépasse un seuil
"""


def generate_drift_report(reference_scores, production_scores, output_path: str) -> None:
    raise NotImplementedError("TODO: rapport Evidently AI (data drift + prediction drift)")
