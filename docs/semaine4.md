# Semaine 4 : tests approfondis et qualité (travail individuel)

Mesures réalisées dans la copie de préparation Linux, Python 3.12, avec le modèle demo du TP3. À confirmer sur le poste Windows et dans GitHub Actions.

## 1. Couverture

- Avant : 91 % (63/69 instructions couvertes). Dans api/main.py, la réponse 503, la panne 500 et le lancement direct Uvicorn n'étaient pas testés.
- Après : 100 % (86/86 instructions). Seul le bloc de lancement direct Uvicorn est exclu car les tests utilisent TestClient et ne démarrent pas un serveur.
- 82 tests réussis, 3 ignorés (copie sans historique Git), 1 échec attendu documenté.

## 2. Défauts trouvés

| Symptôme | Test | Correction |
| --- | --- | --- |
| Erreur sur une chaîne de blancs, détail non standard | Limites et test de propriété | Validation Pydantic, détail 422 standard |
| Prédiction forcée sur texte inconnu | test_abstention | Abstention sous 0,60 |
| ValueError interne renvoyée comme erreur client | test_panne_modele | 500 générique, journal serveur |
| Classes inattendues acceptées au démarrage | test_classes_inattendues | Vérification du modèle au démarrage |

## 3. Seuil d'abstention

Sur les 58 avis de test demo : à 0,50, 58 réponses, 7 erreurs (87,9 % de justesse) ; à 0,60, 42 réponses, 2 erreurs (95,2 %) ; à 0,70, 37 réponses, aucune erreur. Je retiens 0,60 : 16 avis sur 58 (27,6 %) sont confiés à un humain, 5 erreurs sont évitées par rapport à 0,50. Le score n'est pas une garantie de vérité.

## 4. Jeu d'or

20 avis synthétiques originaux préparés pour ce TP, dont 6 difficiles : 8 justes, 11 abstentions et 1 erreur franche déclarée (le modèle classe « Je déconseille cet article inutile » comme positif). Le cas reste dans les tests avec xfail strict ; le modèle demo manque de vocabulaire et comprend mal la négation et l'ironie.

## 5. Outils statiques

Avant : 11 remarques ruff (imports, noms ambigus, exceptions et zip), zéro mypy. Après : aucune remarque des deux outils. Aucun des quatre défauts fonctionnels du tableau n'était directement signalé par eux. Les types renforcent le contrat, mais les tests vérifient aussi le comportement.
