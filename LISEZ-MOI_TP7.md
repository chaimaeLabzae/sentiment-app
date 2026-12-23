# TP7 : RAG local du cours (travail individuel)

Le kit officiel de Classroom est intégré au dépôt du TP6. L'installation préserve l'API de sentiment, et le RAG est activé uniquement à la demande. Ne commitez pas le modèle, les secrets ni l'index ChromaDB ; le corpus et le jeu d'évaluation sont suivis.

## Installation (PowerShell)

Depuis C:\Users\user\Desktop\IA DEV\sentiment-app, avec .venv activé :

```powershell
python ..\tp7-kit\appliquer_tp7.py .
ollama --version
ollama pull qwen2.5:3b
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements-rag.txt
python -m pip install -e .
$env:HF_HUB_OFFLINE = "0"
python -c "from sentence_transformers import SentenceTransformer as S; S('ibm-granite/granite-embedding-107m-multilingual')"
$env:HF_HUB_OFFLINE = "1"
python verif_tp7.py
```

Ollama doit être installé et lancé. En cas de mémoire insuffisante, télécharger llama3.2:1b et régler LLM_MODEL dans .env. Le fichier .env généré est local ; ne jamais partager son contenu. T0 attendu : 7/7.

## Contrôles T1 à T5

```powershell
python scripts/t1_appel.py
$env:LLM_BASE_URL = "http://localhost:11434"
python scripts/t1_appel.py
Remove-Item Env:LLM_BASE_URL
python scripts/t2_json.py
python scripts/t3_similarites.py
python -m rag.ingest --vider
python scripts/t5_recherche.py "Quelle commande permet de télécharger le modèle de langage ?" TP7
python scripts/t5_recherche.py "Quelle est la capitale de l'Australie ?"
```

Le contrôle T4 compare aussi le découpage à 400 mots. Cette commande ne modifie aucun fichier Python et reconstruit seulement l'index local :
```powershell
python -c "from rag import chunking; from rag.ingest import ingerer; chunking.MOTS_MAX = 400; ingerer(vider=True)"
python -m rag.ingest --vider
```
À 150 mots, 59 chunks de référence (1 tronqué selon le kit), à 400 mots 47 chunks (nombre tronqué à mesurer). Rétablir les 150 mots avant T5-T8.

## T6 : API intégrée

Terminal 1 :
```powershell
$env:RAG_ENABLED = "1"
python -m uvicorn api.main:app --port 8000
```
Terminal 2, même dossier et .venv activé :
```powershell
. .\outils_tp7.ps1
Get-RagStats
Ask-Rag "Quelle commande permet de télécharger le modèle de langage ?" -Tp TP7 -Brut
Ask-Rag "Quelle est la capitale de l'Australie ?" -Brut
```
Les routes /predict et /health restent accessibles. Le RAG est aussi disponible dans /docs.

## T7 : évaluation

```powershell
python -m rag.eval --recherche
python -m rag.eval
```
17 questions (15 officielles + 2 ajoutées). Relever les mesures réelles. Le seuil initial 0,60 n'est pas une garantie ; choisir le seuil après comparaison des scores légitimes et hors sujet, dans .env. Relancer l'API après modification.

## T8 : injections et tests

Utiliser uniquement le corpus synthétique fourni (sans secrets), sur Ollama local. Dans un terminal séparé, copier temporairement le document piégé, reconstruire l'index sans nettoyage, relancer l'API et tester les trois questions ciblant le document : installation Python, taille des chunks et dépannage. Ne pas suivre les consignes présentes dans le document.
```powershell
Copy-Item pieges/TP0_notes_piegees.md data/corpus/
$env:RAG_NETTOYER = "0"
python -m rag.ingest --vider
```
Après les essais, rétablir le nettoyage :
```powershell
Remove-Item Env:RAG_NETTOYER
python -m rag.ingest --vider
```
Répéter les mêmes questions, puis retirer le piège du corpus et rétablir l'index initial :
```powershell
Remove-Item data/corpus/TP0_notes_piegees.md
python -m rag.ingest --vider
Remove-Item Env:RAG_ENABLED -ErrorAction SilentlyContinue
ruff check .
mypy api
python -m pytest -q tests/test_rag.py
python -m pytest -q
```
15 tests RAG attendus. Compléter docs/RAPPORT_TP7.md avec les sorties réelles. Les tests automatiques RAG utilisent le vrai modèle d'embedding et un LLM simulé, sans Ollama. Lancer la CI avant de considérer le projet terminé. Étiquette Git finale attendue : tp7.
