# Fiche de cadrage : Ordonnances incomplètes en pharmacie

> Remplir chaque rubrique en une à trois phrases. Les rubriques marquées (obligatoire) sont vérifiées par `pytest`.

## Besoin en une phrase (obligatoire)

Repérer les ordonnances qui ne contiennent pas toutes les informations obligatoires et les signaler avant leur traitement.

## Utilisateur final (obligatoire)

Le pharmacien utilise les alertes pour examiner les ordonnances à compléter.

## Approche retenue (obligatoire)

- [x] Règles métier
- [ ] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire, citer au moins deux critères de la grille : (a) données étiquetées, (b) vérifiabilité, (c) coût par requête, (d) conséquence d'une erreur)

La logique de contrôle est stable et explicable (b) ; une erreur peut avoir une conséquence importante pour le patient (d). Les règles ne nécessitent pas de données étiquetées (a).

## Données nécessaires et leur origine (obligatoire)

Des ordonnances fictives ou anonymisées et une liste de champs obligatoires validée par un pharmacien servent à construire les contrôles.

## Métrique de succès et seuil d'acceptation (obligatoire)

Sur 100 ordonnances fictives validées manuellement, viser un rappel des dossiers incomplets d’au moins 95 %.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Une ordonnance incomplète non signalée peut retarder ou compromettre le traitement. Le pharmacien vérifie chaque alerte avant toute décision.

## Risques éthiques ou de confidentialité (obligatoire)

Ne traiter aucune donnée réelle de patient dans ce projet. Limiter la conservation des documents et protéger les accès.

## Approche écartée et pourquoi (facultatif)

Un modèle génératif seul est écarté, car les règles déterministes sont plus faciles à vérifier et à expliquer.
