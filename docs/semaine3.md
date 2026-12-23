# Semaine 3 : l'API — compte rendu

## 1. Pourquoi l'API refuse-t-elle de démarrer sans le modèle ?

Le modèle est chargé par le lifespan avant que l'API puisse accepter des requêtes. Lors du test sans le fichier models/sentiment.joblib, le démarrage a échoué avec FileNotFoundError et Application startup failed : l'utilisateur ne peut donc pas appeler un service qui ne sait pas prédire. Le code 503 concerne seulement un service qui tourne mais dont le classificateur n'est pas disponible.

## 2. Un texte vide est refusé deux fois : est-ce redondant ?

Pydantic contrôle le contrat HTTP et rejette un texte vide, un champ manquant ou un entier avec le code 422. La fonction predict() protège aussi le modèle lorsqu'il est appelé directement depuis Python, ou lorsque le texte contient uniquement des espaces : les vérifications sont complémentaires.

## Vérifications réalisées sur le modèle de démonstration

- GET /health : HTTP 200, status OK.
- Avis positif : HTTP 200, POSITIVE, score 0,777.
- Avis négatif : HTTP 200, NEGATIVE, score 0,7465.
- Texte vide, champ manquant et type incorrect : HTTP 422.
- Sans modèle : échec du démarrage et fichier restauré après le test.
- Tests de l'API : 6 passed.

Les vérifications ci-dessus ont été exécutées dans l'environnement de préparation du kit. Les captures et les résultats sur Windows restent à renseigner dans le journal.
