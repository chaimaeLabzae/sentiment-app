"""Adaptateur du modèle TP2 : contrat de sortie et abstention."""
import sys
from pathlib import Path
from typing import TypedDict

from api.schemas import Label

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "src"))
from predict import charger_modele  # noqa: E402
from predict import predict as _predict  # noqa: E402

SEUIL_ABSTENTION = 0.60
ETIQUETTES: dict[str, Label] = {"positive": "POSITIVE", "negative": "NEGATIVE"}


class PredictionAPI(TypedDict):
    label: Label
    score: float
    text: str


class SentimentClassifier:
    """Charge et valide le modèle avant de servir une requête."""

    model_name = "tfidf-logreg (TP2, models/sentiment.joblib)"

    def __init__(self) -> None:
        pipeline = charger_modele()
        if set(pipeline.classes_) != set(ETIQUETTES):
            raise ValueError("classes inattendues du modèle")

    def predict(self, text: str) -> PredictionAPI:
        r = _predict(text)
        label: Label = ETIQUETTES[r["label"]]
        if r["score"] < SEUIL_ABSTENTION:
            label = "INDETERMINE"
        return {"label": label, "score": r["score"], "text": text[:100]}


def load_model() -> SentimentClassifier:
    return SentimentClassifier()
