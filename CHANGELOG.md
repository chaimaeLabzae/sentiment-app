# Journal des versions

Le numéro de version suit les TP : 0.N.0 à la fin du TP N. Chaque version publiée porte une étiquette Git `v0.N.0`.

## 0.7.0 (TP7) : RAG local

- Recherche ChromaDB, réponse citée en JSON via Ollama, abstention et évaluation.
- Routes opt-in /v1/rag et tests dédiés.

## 0.6.0 (TP6) : le paquet

- Paquet installable avec pip, version unique 0.6.0, commandes sentiment predict, serve et ui.
- Prédiction déplacée dans sentiment_app, API sans modification de sys.path et compatibilité avec src/predict.py.
- Modèle externe configurable via SENTIMENT_MODELE ; dépendances déclarées et scikit-learn limité à 1.5.
- CI étendue : construit une roue, l'installe en environnement neuf puis teste une prédiction hors du dépôt.

## 0.5.0 (TP5) : l'interface

- Page Streamlit : un avis, ou un fichier d'avis ; le client HTTP traduit chaque réponse de l'API.

## 0.4.0 (TP4) : tests et qualité

- Contrat d'entrée testé, abstention `INDETERMINE`, jeu d'or, tests d'intégration, contrat typé, ruff, mypy, pre-commit.

## 0.3.0 (TP3) : l'API

- FastAPI : `/health`, `/predict`, contrat Pydantic ; la CI entraîne le modèle avant les tests.

## 0.2.0 (TP2) : le modèle

- TF-IDF et régression logistique ; les métriques sont versionnées, le modèle ne l'est pas.

## 0.1.0 (TP1) : le cadrage

- Environnement Python 3.11, structure du dépôt, trois fiches de cadrage, dépôt GitHub adapté au travail individuel.
