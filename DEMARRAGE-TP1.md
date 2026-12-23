# TP1 — reprise sur Windows (PowerShell)

Ce dossier contient le kit officiel du professeur, les fiches de cadrage complétées et le journal de bord du TP1.

## Vérifications réalisées
- Python 3.12.16 dans un environnement virtuel (le cours recommande Python 3.11).
- Dépendances nécessaires aux tests : pandas 2.2.3, scikit-learn 1.5.2 et pytest 8.3.5.
- Tests des fiches : 12 passed.
- Suite du TP1 avant le premier commit : 35 passed, 3 skipped.
- Diagnostic : 0 erreur, 2 avertissements (Python 3.12 et historique Git vide).

La ligne pyarrow==21.0.* a été retirée de requirements.txt conformément au guide du professeur (incompatibilité avec MLflow 2.17). Les autres dépendances sont conservées.

## À faire sur ton poste
Décompresse ce dossier dans C:\IA-DEV, puis ouvre PowerShell à la racine du projet.
Ne modifie pas les résultats du journal sans exécuter les commandes sur ton poste.

```powershell
cd C:\IA-DEV\sentiment-app
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip freeze | Out-File -Encoding utf8 requirements.lock
git init -b main
python scripts/check_setup.py
python -m pytest -q
git add -A
git status
git commit -m "TP1 : environnement, structure et cadrage"
```

Créer un dépôt GitHub privé vide nommé sentiment-app, puis :

```powershell
git remote add origin https://github.com/VOTRE-LOGIN/sentiment-app.git
git push -u origin main
```

Compléter les membres du binôme dans README.md. Le deuxième membre doit effectuer un véritable commit avec son propre compte ; ensuite lancer les tests et le contrôle sur un clone frais. Le guide du professeur attend alors 38 passed. Ajouter les captures réelles dans docs/captures/ et compléter le journal. Aucun commit ni push n'a été réalisé automatiquement.
