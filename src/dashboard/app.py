"""
Dashboard Streamlit de démonstration DefectScope.

Fonctionnalités prévues:
- Upload d'une image de pièce industrielle
- Appel à l'API /predict et affichage du score + heatmap
- Historique de production simulé (graphique des scores dans le temps)
- Indicateur de drift (branché sur src/monitoring/drift_report.py)

Lancer en local:
    streamlit run src/dashboard/app.py
"""

import streamlit as st

st.set_page_config(page_title="DefectScope", layout="wide")
st.title("🔍 DefectScope — Contrôle qualité visuel industriel")

st.info("TODO: brancher l'upload d'image + appel API + affichage heatmap")
