"""Frontières de l'entrée et propriétés de l'API."""
import json
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

MODELE = Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib"
pytestmark = pytest.mark.skipif(not MODELE.exists(), reason="modèle non produit : python src/train.py")


@pytest.fixture(scope="module")
def client():
    from fastapi.testclient import TestClient

    from api.main import app

    with TestClient(app) as c:
        yield c


def en_json(valeur: object) -> bytes:
    return json.dumps(valeur).encode("utf-8")


CAS = [
    pytest.param(en_json({"text": ""}), 422, id="vide"),
    pytest.param(en_json({"text": " \t\n "}), 422, id="blancs"),
    pytest.param(en_json({"text": "a"}), 200, id="un-caractere"),
    pytest.param(en_json({"text": "a" * 2000}), 200, id="2000"),
    pytest.param(en_json({"text": "a" * 2001}), 422, id="2001"),
    pytest.param(en_json({}), 422, id="absent"),
    pytest.param(en_json({"text": 42}), 422, id="type"),
    pytest.param(b"pas du json", 422, id="json-invalide"),
]


def verifier_erreur(reponse):
    assert reponse.status_code == 422
    erreurs = reponse.json()["detail"]
    assert isinstance(erreurs, list) and erreurs
    assert all({"loc", "msg", "type"} <= e.keys() for e in erreurs)


def verifier_prediction(reponse):
    assert reponse.status_code == 200
    corps = reponse.json()
    assert corps["label"] in {"POSITIVE", "NEGATIVE", "INDETERMINE"}
    assert 0 <= corps["score"] <= 1


@pytest.mark.parametrize("corps, code_attendu", CAS)
def test_frontieres_du_contrat(client, corps, code_attendu):
    reponse = client.post("/predict", content=corps, headers={"Content-Type": "application/json"})
    if code_attendu == 422:
        verifier_erreur(reponse)
    else:
        verifier_prediction(reponse)


@settings(deadline=None)
@given(st.text(min_size=1, max_size=2000).filter(lambda s: bool(s.strip())))
def test_textes_valides(client, texte):
    verifier_prediction(client.post("/predict", json={"text": texte}))


@settings(deadline=None)
@given(st.text(alphabet=" \t\r\n\u00a0", min_size=1, max_size=2000))
def test_textes_blancs(client, texte):
    verifier_erreur(client.post("/predict", json={"text": texte}))


def test_abstention(client):
    reponse = client.post("/predict", json={"text": "xqzv nblorp"})
    verifier_prediction(reponse)
    assert reponse.json()["label"] == "INDETERMINE"
