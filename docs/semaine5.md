# Semaine 5 : l'interface (travail individuel)

Observations dans la copie de préparation, avec le modèle de démonstration du TP3 et l'API du TP4. Les tests AppTest vérifient les principaux affichages ; l'essai dans le navigateur Windows, le téléchargement CSV et la CI restent à confirmer.

## 1. Pourquoi l'interface n'importe-t-elle jamais predict() ni le fichier .joblib ?

L'interface est indépendante du modèle. Elle appelle l'API HTTP via le client, ce qui permet de réentraîner ou remplacer le modèle sans modifier Streamlit. Le serveur est le seul responsable du chargement et de la prédiction.

## 2. Que montre l'interface quand le modèle hésite ?

Le texte inventé « xqzvb wlkptr grombu » obtient INDETERMINE avec une confiance de 51,62 %. La page affiche « Je ne sais pas : à faire vérifier par un humain ». C'est préférable à une décision forcée alors que le score est inférieur au seuil de 60 %.

## 3. Que voit l'utilisateur quand l'API tombe ? Et le fichier d'exemple ?

Si l'API est inaccessible, la page indique « API injoignable : lancez d'abord uvicorn api.main:app ». Les réponses 422 et 503 sont également traduites en messages clairs. Sur les six avis de data/avis_exemple.csv, l'appel du client à l'API a donné trois positifs, deux négatifs et une abstention : un avis est donc à faire vérifier.

## Vérifications

12 nouveaux tests réussis ; ruff et mypy sans erreur ; couverture de l'API 100 %. Au total : 94 réussis, 3 ignorés faute d'historique Git dans la copie de préparation et 1 échec attendu hérité du TP4.
