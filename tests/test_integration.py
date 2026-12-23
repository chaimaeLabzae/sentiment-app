"""Tests du démarrage et des pannes du modèle."""
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from api import model
from api.main import app

MODELE = Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib"
pytestmark = pytest.mark.skipif(not MODELE.exists(), reason="modèle non produit : python src/train.py")


def test_demarrage_reel_charge_le_modele():
    with TestClient(app) as client:
        reponse = client.get("/health")
    assert reponse.status_code == 200
    assert "TP2" in reponse.json()["model"]


def test_absence_modele(monkeypatch, tmp_path):
    import predict

    predict.charger_modele.cache_clear()
    try:
        monkeypatch.setattr(predict, "MODELE", tmp_path / "absent.joblib")
        with pytest.raises(FileNotFoundError), TestClient(app):
            pass
    finally:
        predict.charger_modele.cache_clear()


def test_modele_non_charge(monkeypatch):
    with TestClient(app) as client:
        monkeypatch.setattr(app.state, "classifier", None)
        assert client.get("/health").status_code == 503
        assert client.post("/predict", json={"text": "bonjour"}).status_code == 503


@pytest.mark.parametrize("exception", [RuntimeError, ValueError])
def test_panne_modele(monkeypatch, exception):
    def panne(_texte):
        raise exception("bug interne confidentiel")

    with TestClient(app) as client:
        monkeypatch.setattr(app.state.classifier, "predict", panne)
        r = client.post("/predict", json={"text": "bonjour"})
    assert r.status_code == 500
    assert r.json() == {"detail": "Erreur interne du serveur"}


def test_classes_inattendues(monkeypatch):
    monkeypatch.setattr(model, "charger_modele", lambda: SimpleNamespace(classes_=["autre"]))
    with pytest.raises(ValueError, match="classes inattendues"), TestClient(app):
        pass
