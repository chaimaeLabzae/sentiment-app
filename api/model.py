"""Adaptateur du modèle TP2 : contrat de sortie et abstention."""
from typing import TypedDict

from api.schemas import Label
from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as _predict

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
