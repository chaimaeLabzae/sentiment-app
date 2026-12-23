# Fiche de cadrage : Priorisation des avis négatifs

> Remplir chaque rubrique en une à trois phrases. Les rubriques marquées (obligatoire) sont vérifiées par `pytest`.

## Besoin en une phrase (obligatoire)

Classifier automatiquement les avis clients en français afin de mettre en priorité ceux qui expriment une insatisfaction.

## Utilisateur final (obligatoire)

Le service client consulte les avis négatifs détectés pour organiser le traitement des réclamations.

## Approche retenue (obligatoire)

- [ ] Règles métier
- [x] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire, citer au moins deux critères de la grille : (a) données étiquetées, (b) vérifiabilité, (c) coût par requête, (d) conséquence d'une erreur)

Des avis associés à une étiquette positive ou négative sont disponibles ou annotables (a). Le volume de textes rend souhaitable un faible coût par prédiction (c).

## Données nécessaires et leur origine (obligatoire)

Des avis publics en français, par exemple un jeu de données Allociné, et des exemples fictifs annotés POSITIVE ou NEGATIVE.

## Métrique de succès et seuil d'acceptation (obligatoire)

Sur un jeu de test séparé, viser un F1 macro supérieur ou égal à 0,85 et un rappel de la classe négative supérieur ou égal à 0,90.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Un avis négatif mal classé risque de rester sans réponse. Un agent du service client relit les cas incertains avant de clore une réclamation.

## Risques éthiques ou de confidentialité (obligatoire)

Anonymiser les avis et retirer les identifiants de clients. Examiner les biais liés au vocabulaire, à l’ironie et aux différents styles d’expression.

## Approche écartée et pourquoi (facultatif)

Les seules règles par mots-clés ne gèrent pas correctement la négation et les expressions ambiguës.
