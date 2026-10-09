<p align="center">
  <img src="assets/defectscope-banner.gif" width="480" alt="DefectScope">
</p>

# DefectScope

**Détection d'anomalies visuelles non-supervisée pour le contrôle qualité industriel — pipeline end-to-end avec MLOps, CI/CD et déploiement edge.**

![CI](https://img.shields.io/badge/CI-GitHub%20Actions-blue)
![Docker](https://img.shields.io/badge/container-Docker-2496ED)
![status](https://img.shields.io/badge/status-in%20progress-yellow)

> 🔧 Détecte des défauts sur des pièces industrielles (rayures, fissures, pièces manquantes) **sans exemples de défauts à l'entraînement**, avec export du modèle pour déploiement edge (ONNX quantized / OpenVINO) et monitoring complet en production.

---

## Sommaire

- [Pourquoi ce projet](#pourquoi-ce-projet)
- [Architecture](#architecture)
- [Structure du repo](#structure-du-repo)
- [Stack technique](#stack-technique)
- [Roadmap & planning](#roadmap--planning)
- [Démarrage rapide](#démarrage-rapide)
- [Résultats](#résultats)

---

## Pourquoi ce projet

En usine, les pièces défectueuses sont rares : on ne peut pas entraîner un classifieur supervisé classique par manque d'exemples de défauts. DefectScope utilise des méthodes **d'anomaly detection non-supervisée** (PatchCore, PaDiM) entraînées uniquement sur des pièces "normales", puis va jusqu'au bout de la chaîne :

`Entraînement → Tracking d'expériences → Optimisation edge → API → Monitoring → CI/CD → Déploiement`

Dataset : **[MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad)**, benchmark de référence en detection d'anomalies industrielles.

## Architecture

Voir [docs/architecture.md](docs/architecture.md) pour le diagramme complet.

```
Image → Preprocessing → Modèle (PatchCore/PaDiM) → Score + Heatmap
                                    │
                        ┌───────────┴────────────┐
                   Export ONNX              API FastAPI
                   + Quantization                │
                        │              ┌─────────┴─────────┐
                  Benchmark Edge   Dashboard Streamlit   Prometheus/Grafana
                (OpenVINO/TensorRT)                       + Evidently AI (drift)
```

## Structure du repo

```
DefectScope/
├── .github/workflows/       # CI (lint, tests, build) + CD (push image, release)
├── configs/                 # Configs Hydra (data, modèle)
├── data/                    # Données brutes/traitées (versionnées via DVC, pas dans git)
├── src/
│   ├── data/                 # Téléchargement + preprocessing
│   ├── models/                # Entraînement, évaluation, export ONNX
│   ├── api/                   # API FastAPI (inférence, schémas)
│   ├── monitoring/            # Drift (Evidently) + métriques custom
│   └── dashboard/              # Dashboard Streamlit de démo
├── tests/                    # Tests pytest (data, modèle, API)
├── docker/                   # Dockerfiles (api, dashboard) + docker-compose + prometheus.yml
├── docs/                     # Architecture, benchmark edge
├── scripts/                  # Scripts d'entraînement / benchmark
├── dvc.yaml                  # Pipeline DVC (download → train → export)
├── requirements.txt
├── pyproject.toml            # Config ruff + pytest
└── .pre-commit-config.yaml
```

## Stack technique

| Domaine              | Outils |
|----------------------|--------|
| Anomaly detection    | `anomalib` (PatchCore, PaDiM) |
| Tracking / config    | MLflow, Hydra |
| Data versioning      | DVC |
| Export / optimisation| ONNX, ONNX Runtime, quantization INT8, OpenVINO |
| API                  | FastAPI, Pydantic |
| Monitoring           | Prometheus, Grafana, Evidently AI |
| Interface            | Streamlit |
| Conteneurisation     | Docker, Docker Compose |
| CI/CD                | GitHub Actions, GHCR |
| Qualité              | pytest, ruff, pre-commit |

## Roadmap & planning

Planning indicatif sur **5 semaines**, en avançant phase par phase (chaque phase doit rester fonctionnelle avant de passer à la suivante).

### Semaine 1 — Fondations & données
- [ ] Initialiser le repo Git + pousser la structure sur GitHub
- [ ] Créer l'environnement virtuel, installer `requirements.txt`
- [ ] Installer et configurer DVC (`dvc init`, remote local ou S3/GDrive)
- [ ] Télécharger MVTec AD (au moins 2-3 catégories : `bottle`, `hazelnut`, `screw`) → `src/data/download.py`
- [ ] Explorer les données dans `notebooks/01_exploration.ipynb`
- [ ] Versionner le dataset avec `dvc add data/raw/mvtec_ad`
- **Objectif fin de semaine** : dataset téléchargé, versionné, exploré.

### Semaine 2 — Modélisation & tracking
- [ ] Implémenter `src/data/preprocessing.py` (transform partagé train/inférence)
- [ ] Implémenter `src/models/train.py` avec `anomalib` (PatchCore d'abord, PaDiM en comparaison)
- [ ] Configurer MLflow (tracking local via `mlflow ui`) pour logger hyperparamètres + métriques
- [ ] Lancer plusieurs runs (backbone différent, catégories différentes) et comparer dans MLflow
- [ ] Implémenter `src/models/evaluate.py` (AUROC image/pixel-level, heatmaps)
- **Objectif fin de semaine** : modèle entraîné, métriques trackées, meilleur run identifié.

### Semaine 3 — Optimisation edge & API
- [ ] Implémenter `src/models/export_onnx.py` (export + vérification de parité PyTorch/ONNX)
- [ ] Ajouter la quantization INT8 et comparer les performances (accuracy vs latence)
- [ ] Benchmarker PyTorch vs ONNX vs ONNX quantized vs OpenVINO → remplir `docs/benchmark_edge.md`
- [ ] Implémenter `src/api/inference.py` (chargement modèle + inférence)
- [ ] Compléter `src/api/main.py` (`/predict` fonctionnel, retour heatmap encodée en base64)
- [ ] Écrire les tests `tests/test_api.py` et `tests/test_model.py` (retirer les `@pytest.mark.skip`)
- **Objectif fin de semaine** : API fonctionnelle en local, modèle optimisé et benchmarké.

### Semaine 4 — Conteneurisation, CI/CD & monitoring
- [ ] Finaliser `docker/Dockerfile.api` et `docker/Dockerfile.dashboard`, tester `docker-compose up`
- [ ] Compléter `src/dashboard/app.py` (upload image, appel API, affichage heatmap, historique simulé)
- [ ] Vérifier que `.github/workflows/ci.yml` passe (lint, tests, build Docker) sur chaque push
- [ ] Configurer `.github/workflows/cd.yml` pour push l'image sur GHCR au tag `v*`
- [ ] Implémenter `src/monitoring/drift_report.py` (Evidently AI) et générer un premier rapport
- [ ] Ajouter les métriques custom Prometheus (`src/monitoring/metrics.py`) + dashboard Grafana basique
- **Objectif fin de semaine** : stack complète qui tourne en local via Docker Compose, CI verte.

### Semaine 5 — Déploiement & polish CV
- [ ] Déployer l'API + dashboard sur un hébergeur gratuit (Hugging Face Spaces / Render / Fly.io)
- [ ] Ajouter un lien de démo public en haut du README
- [ ] Compléter `docs/architecture.md` avec un vrai diagramme (Mermaid déjà en place, à affiner)
- [ ] Ajouter un GIF/screenshot de démo dans le README (section "Résultats")
- [ ] Écrire la section "Résultats" avec les vraies métriques (AUROC, latence edge, etc.)
- [ ] Ajouter un tag `v1.0.0` pour déclencher le premier build CD
- [ ] Relire le README comme si tu étais un recruteur (clarté, lien démo, métriques visibles en haut)
- **Objectif fin de semaine** : projet démontrable en 2 minutes en entretien, lien public fonctionnel.

### Bonus (si le temps le permet)
- [ ] Petit script Terraform pour provisionner l'hébergement cloud (montre les compétences IaC)
- [ ] Comparaison multi-catégories MVTec (pas seulement `bottle`)
- [ ] Explication des anomalies via un LLM (courte description texte à partir de la heatmap + métadonnées)

## Démarrage rapide

```bash
# 1. Environnement
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pre-commit install

# 2. Données
dvc init
python -m src.data.download

# 3. Entraînement
python -m src.models.train model=patchcore data.category=bottle
mlflow ui  # http://localhost:5000

# 4. Export edge
python -m src.models.export_onnx

# 5. Stack complète (API + dashboard + MLflow + monitoring)
docker compose -f docker/docker-compose.yml up --build
```

- API : http://localhost:8000/docs
- Dashboard : http://localhost:8501
- MLflow : http://localhost:5000
- Grafana : http://localhost:3000

## Résultats

_À compléter en semaine 5 avec les vraies métriques._

| Catégorie MVTec | AUROC image-level | AUROC pixel-level | Latence (ONNX, CPU) |
|------------------|--------------------|---------------------|------------------------|
| bottle           | —                  | —                   | —                      |
| hazelnut         | —                  | —                   | —                      |

---

*Projet réalisé dans le cadre d'un portfolio personnel — Mohammed-Amine SALHI.*
