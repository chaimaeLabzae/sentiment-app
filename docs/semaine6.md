# Semaine 6 : le paquet (travail individuel)

Observations réalisées dans la copie de préparation Linux avec Python 3.12 et scikit-learn 1.5.2. À confirmer sous Windows et sur GitHub Actions.

## 1. Pourquoi le modèle n'est-il pas dans la roue ? Comment le paquet le trouve-t-il ?

La roue contient uniquement le code Python et ses métadonnées. Le modèle entraîné est un artefact qui évolue indépendamment du code et peut être volumineux. Par défaut, le paquet cherche models/sentiment.joblib relativement à son emplacement ; la variable SENTIMENT_MODELE permet de choisir un autre fichier.

## 2. Qu'est-ce qui a changé dans api/model.py ?

Le code de prédiction est désormais dans sentiment_app/predict.py et l'API l'importe directement. Elle ne modifie plus sys.path. Le fichier src/predict.py conserve la compatibilité avec les anciens scripts et tests. Un seul modèle et un seul seuil d'abstention sont utilisés par la CLI et l'API.

## 3. La roue installée hors du dépôt

La construction a produit sentiment_app-0.6.0-py3-none-any.whl, contenant api, ui, sentiment_app et les métadonnées, sans données, tests ou modèle. Dans un nouvel environnement virtuel à l'extérieur du dépôt, pip a installé le paquet et ses dépendances. La commande sentiment --version affiche 0.6.0. Sans le modèle, elle affiche un message explicite et retourne 1 ; en fournissant SENTIMENT_MODELE, elle renvoie POSITIVE avec un score de 0.777. scikit-learn est limité à la série 1.5 pour conserver la compatibilité du modèle sérialisé.

## Vérifications

- La CLI donne également INDETERMINE avec un score de 0.5162 pour un texte inconnu.
- Les six nouveaux tests passent ; 100 tests réussis, trois tests Git ignorés dans la copie sans commit, un xfail hérité du TP4.
- Ruff et mypy : aucune erreur. Couverture API : 100 %.
- Lancement des commandes serve et ui, CI et publication de l'étiquette : à confirmer sur le poste Windows.
