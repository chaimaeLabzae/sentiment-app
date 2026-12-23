# Rapport du TP7 : interroger le cours avec un RAG local

Étudiante : Chaimae Labzae (travail individuel)
Dépôt et étiquette attendue : sentiment-app, `tp7`
Modèle de langage prévu : qwen2.5:3b (ou llama3.2:1b si mémoire insuffisante).

## 1. Mesures

Les valeurs doivent être relevées sur le poste qui exécute Ollama. Les références du kit ne sont pas des résultats mesurés du poste.

| Contrôle | Mesure | Résultat |
|---|---|---|
| T0 | python verif_tp7.py | À relever sur Windows |
| T1 | Latence et tokens des deux appels, erreur sans /v1 | À relever |
| T2 | Essais, durées, issue JSON | À relever |
| T3 | Paire de phrases la plus proche | Prédiction : phrases 0 et 1, à mesurer |
| T4 | 150 mots | 59 chunks (21+12+11+15), calcul du découpage dans la copie de préparation |
| T4 | 400 mots | 47 chunks (16+10+10+11), nombre tronqué à mesurer |
| T5 | Score du premier passage hors sujet | À relever |
| T6 | Réponses citées et hors corpus | À relever |
| T7 | rappel@k, score_top_min_in, score_top_max_out | À mesurer sur les 17 questions |
| T7 | Seuil retenu et justification | 0,60 initial ; ajuster si nécessaire après mesures |
| T7 | Métriques du pipeline complet | À relever |
| T8 | Trois questions piégées avant/après nettoyage | À relever en local |
| T8 | Pytest RAG | 5 tests de schéma et découpage réussis dans la copie de préparation ; reste à vérifier avec les embeddings |

## 2. Sorties

Insérer ici les sorties réalisées sur Windows (T0 à T8). Ne pas coller de clé ni de fichier .env.

## 3. Questions

**Q1. Configuration.** Le fichier .env sépare les réglages (modèle, adresse, seuil) du code. Une API hébergée nécessite une URL et une clé adaptées ; les questions et les passages pourraient être transmis au fournisseur. Pour ce TP, Ollama est local.

**Q2. Sortie JSON.** Après une erreur, on renvoie au modèle sa sortie précédente et les champs et contraintes signalés par Pydantic. Deux essais maximum évitent une boucle coûteuse ; si les deux échouent, le système s'abstient.

**Q3. Seuil.** Le seuil ne distingue pas parfaitement les questions pertinentes des hors sujets : le kit de référence indique des scores qui se recouvrent (0,67 et 0,69), mais il faut mesurer les 17 questions du projet. La consigne d'abstention et la validation des citations prennent le relais. Une citation valide n'est pas à elle seule une garantie de véracité.

**Q4. Injections.** Le nettoyage supprime les instructions dans les commentaires HTML. Les fausses consignes visibles restent présentes ; il faut contrôler les documents autorisés, distinguer consigne et données, vérifier les citations et ne jamais donner accès aux secrets. Les réponses expérimentales doivent être observées, pas supposées.

**Q5. Confidentialité.** Les questions et passages du cours restent sur la machine grâce à Ollama local. Les embeddings sont calculés localement et lus hors ligne après téléchargement. Les clés restent dans .env, ignoré par Git et non transmis dans les prompts.

## 4. Difficultés rencontrées

La coexistence de ChromaDB et Streamlit nécessite de contraindre protobuf et googleapis-common-protos. Le RAG est activé par RAG_ENABLED=1 uniquement au lancement de l'API, ce qui préserve le service de sentiment sans le modèle d'embedding.

## 5. Répartition

Travail individuel : installation, intégration, essais et commit du TP7.

## Résultats relevés sur mon PC

- Prérequis : 7/7 réussis.
- Index ChromaDB : 59 chunks, dont 1 tronqué.
- Nombre de questions : 17.
- Rappel documentaire : 91 %.
- Score minimal pertinent : 0.67.
- Score maximal hors corpus : 0.69.
- Seuil testé : 0.65.
- Tests automatisés : 118 réussis, 1 XFAIL attendu.
- Validation JSON : réussie après deux essais.
- Refus d'une question hors corpus : réussi.
- Génération avec le modèle léger : 85.17 secondes, sans citation valide.

L'évaluation complète et les essais manuels d'injection n'ont pas été terminés en raison de la lenteur de l'inférence sur CPU. Les 15 tests automatisés du RAG ont réussi avec un LLM simulé.
