# Rapport du TP8 — Pipeline Kubeflow

**Étudiante :** Chaimae Labzae — travail individuel  
**Projet :** sentiment-app  
**Objectif :** automatiser la préparation, l'entraînement, la comparaison et la promotion d'un modèle d'analyse de sentiment.

Le TP utilise le kit et le corrigé publiés par l'enseignant sur Classroom, avec le jeu de données du kit. Les résultats ci-dessous ont été obtenus le 23 décembre 2026 lors d'exécutions réelles du SDK KFP en environnement Linux séparé (Python 3.12, KFP 2.18.3, pandas 3.1.2, scikit-learn 1.10.0), sans cluster Kubernetes. Ce ne sont pas des mesures du PC Windows. La construction Docker et la réception Windows restent à vérifier.

## T1 — Exécution initiale (seuil 0,80)

Avant les modifications des T4 et T5 :

| ngram_max | F1 macro |
|---:|---:|
| 1 | 0,8445 |
| 2 | 0,8368 |
| 3 | 0,7693 |

Sortie relevée : 217 avis en entraînement, 73 avis en test. Meilleur F1 : 0,8445. Modèle promu (F1 = 0,8445). Pipeline SUCCESS en 10,1 s.

Le modèle unigramme est le meilleur de ces essais. Les autres modèles sont moins performants sur ce jeu de démonstration, ce qui ne permet pas de généraliser à tous les jeux de données.

## T2 — Compilation et graphe

Le fichier pipeline.yaml initial contenait quatre lignes image: et une ligne condition:. La compilation ne lance aucun entraînement.

Graphe final du workflow après T5 :

```mermaid
flowchart TD
    P[preparer : train et test] --> E1[entrainer n=1]
    P --> E2[entrainer n=2]
    P --> E3[entrainer n=3]
    P --> E4[entrainer n=4]
    E1 --> C[choisir : meilleur F1 et modèle]
    E2 --> C
    E3 --> C
    E4 --> C
    C --> D{F1 >= seuil ?}
    D -->|Oui| M[promouvoir : champion]
    D -->|Non| R[signaler_refus]
```

Les essais sont indépendants. dsl.Collected rassemble les scores et les artefacts modèles. Le compilateur génère la description des dépendances et des conditions, et non les résultats d'entraînement.

## T3 — Refus initial (seuil 0,85)

Les trois F1 sont identiques au T1. Le meilleur score 0,8445 est inférieur au seuil 0,85. Le pipeline s'est terminé en SUCCESS en 9,1 s, sans promotion et sans message explicite de refus.

Ce silence est gênant : la réussite technique du workflow ne signifie pas qu'un nouveau modèle a été approuvé. Il faut distinguer fin correcte de la chaîne et décision métier de promotion.

## T4 — Cache

| Lancement | Durée mesurée Linux | Étapes exécutées |
|---|---:|---|
| Premier, 3 essais | 10,0 s | Préparer, trois entraînements, choisir, promouvoir |
| Deuxième, mêmes entrées | 0,0 s (arrondi par le script) | Aucune |
| Troisième, ajout de n=4 | 3,2 s | Nouvel entraînement, choisir, promouvoir |

Le quatrième essai a obtenu un F1 macro de 0,7564 ; le meilleur modèle reste n=1. Le cache réutilise les sorties des étapes dont les entrées et le composant n'ont pas changé.

## T5 — Refus explicite

Le composant ajouté reprend le corrigé officiel :

```python
@dsl.component(base_image=IMAGE)
def signaler_refus(f1: float, seuil: float):
    print(f"Refus : F1 = {f1:.4f}, sous le seuil {seuil}")
```

La branche dsl.Else appelle signaler_refus avec le meilleur F1 et le seuil. Résultats de réception :

| Seuil | Meilleur F1 | Trace réelle | Durée Linux |
|---:|---:|---|---:|
| 0,85 | 0,8445 | Refus : F1 = 0.8445, sous le seuil 0.85 | 12,1 s |
| 0,80 | 0,8445 | Modèle promu (F1 = 0.8445) | 11,4 s |

Les deux cas se terminent en SUCCESS ; promotion et refus ne s'affichent jamais ensemble. La recompilation du pipeline final donne cinq lignes image: et deux lignes condition:.

## Discussion — cinq thèmes du support de cours

L'énoncé séparé contenant les formulations exactes des cinq questions n'a pas pu être ouvert. Les réponses suivantes s'appuient sur les thèmes du support officiel et sont à rapprocher des questions exactes si nécessaire.

1. **Orchestration et traçabilité.** Git conserve le code, DVC versionne les données et rejoue des étapes locales, MLflow suit les expériences et le registre des modèles. Kubeflow orchestre le workflow et transmet les sorties entre composants. Docker Compose maintient les services de l'application.
2. **Isolation et DAG.** Le graphe sans cycle impose un ordre exécutable. Chaque composant dispose de son propre environnement ; les imports doivent être disponibles dans la fonction. Les paramètres transmettent les petites valeurs comme le F1, tandis que les artefacts transmettent les fichiers comme le modèle.
3. **Exécution locale et cluster.** En local, les composants tournent successivement via le SDK ; sur Kubernetes ils peuvent tourner dans des pods séparés et en parallèle si les ressources le permettent. La compilation YAML ne suffit pas à l'entraînement. Il faut une image avec les dépendances et un stockage de données accessible au cluster pour passer en production.
4. **Cache et décision.** Le cache évite de recalculer un composant inchangé. Une condition ignore une branche dont le critère n'est pas vérifié ; c'est différent d'une réutilisation par le cache. Un refus doit être journalisé et le modèle déjà servi conservé.
5. **Choix d'un orchestrateur.** Pour une entreprise qui gère dix modèles, les entraînements récurrents, la collaboration, le suivi et les ressources peuvent justifier Kubeflow ou un service géré. Pour sentiment-app, un entraînement de quelques secondes, un seul modèle et une seule étudiante rendent les scripts locaux suffisants ; Kubeflow apporte ici surtout l'apprentissage de l'orchestration. Le coût d'administration doit être comparé au gain.

## Vérification sous Windows et rendu

Depuis le dossier tp8, Docker Desktop démarré :

```powershell
docker build -t tp8-kfp .
docker run --rm -v "${PWD}:/app" tp8-kfp python lancer.py 0.85
docker run --rm -v "${PWD}:/app" tp8-kfp python lancer.py 0.80
docker run --rm -v "${PWD}:/app" tp8-kfp python pipeline.py
Select-String -Path pipeline.yaml -Pattern "image:", "condition:"
```

Durées sur le poste Windows : à relever pendant la réception. Les fichiers local_outputs, pipeline.yaml et journal.txt ne sont pas à commiter. La promotion crée un artefact champion dans le dossier TP8 ; elle ne remplace pas automatiquement le modèle déjà servi par l'API des TP précédents.

## Sources du cours

- [Démarche officielle TP8](https://drive.google.com/file/d/1s8P00KsjkKtLy3Ubat_xa5vXWLN7GCLa/view)
- [Support de concepts Kubeflow](https://drive.google.com/file/d/1yiNeyYyF92gJEwPmlaLJwxg507WMQ83z/view)
- [Kit étudiant](https://drive.google.com/file/d/1opnavzDXLLysJE29asYNqCipT1Jr4rrM/view)
- [Corrigé officiel](https://drive.google.com/file/d/1TU_0s4I5XehqO5GIrsJEXp5ERiNB5wdU/view)

Verification Windows : refus au seuil 0.85, F1 = 0.8445, SUCCESS en 28.4 s. Compilation : 5 images et 2 conditions.
