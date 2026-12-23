# Semaine 2 — Entraînement et évaluation du modèle

Sur le jeu de démonstration (290 avis, dont 58 réservés au test), le pipeline TF-IDF et régression logistique atteint un F1 macro de 0,879 et un rappel de 0,931 pour les avis négatifs. La matrice de confusion montre 2 avis négatifs prédits positifs et 5 avis positifs prédits négatifs, soit 7 erreurs : les avis mitigés, notamment ceux qui contiennent « sauf que », combinent des indices opposés. Les n-grammes ne suffisent pas toujours à saisir la portée de la négation et le sens global ; des représentations contextualisées pourraient améliorer ces cas.

Ces mesures proviennent d'une exécution du kit sur le jeu de démonstration. L'entraînement sur Allociné et les résultats du poste Windows sont à renseigner dans le journal après exécution.
