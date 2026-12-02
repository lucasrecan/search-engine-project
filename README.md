# search-engine-project
Moteur de recherche Python utilisant des embeddings Ollama (nomic-embed-text) pour indexer un corpus textuel et retrouver les documents les plus proches d’une requête via la similarité cosinus. Compare aussi recherche sémantique et recherche lexicale, avec une interface Streamlit.

## Création d’un environnement virtuel

Depuis le dossier du projet, créez un environnement virtuel nommé `.venv` :

```powershell
python -m venv .venv
```

Activez ensuite cet environnement :

- **Windows — PowerShell** :

```powershell
.\.venv\Scripts\Activate.ps1
```

- **Windows — Invite de commandes (CMD)** :

```bat
.venv\Scripts\activate.bat
```

- **Linux / macOS** :

```bash
source .venv/bin/activate
```

Une fois l’environnement actif, son nom (`(.venv)`) apparaît au début de l’invite du terminal. Pour le quitter :

```bash
deactivate
```

## Installation

Installer les dépendances Python dans un environnement virtuel :

```powershell
pip install -r requirements.txt
```

Récupérer le modèle d'embedding avec Ollama :

```powershell
ollama pull nomic-embed-text
```



## Etat du projet

### `embedding_simple.py` et `embedding_simple_plotly.py`

Présentent une représentation manuelle en trois dimensions avec des mots
simples. Les coordonnées et les axes sont définis directement dans les fichiers
pour visualiser des groupes de mots et leurs relations (avec Matplotlib pour
`embedding_simple.py`, ou en WebGL interactif dans le navigateur avec Plotly pour
`embedding_simple_plotly.py`).

```powershell
python embedding_simple.py
python embedding_simple_plotly.py
```

### `lib_embedding.py`

Contient les fonctions principales nécessaires pour faire de l'embedding :

- vectorisation avec le modèle `nomic-embed-text` (`search_document:` / `search_query:`) ;
- calcul de similarité cosinus ;
- chargement et sauvegarde du cache ;
- indexation, recherche sémantique et recherche lexicale (par mots-clés).

### `indexer.py`

Indexe des textes et ajoute leurs vecteurs dans `corpus.json`.

Indexer le corpus intégré :

```powershell
python indexer.py
```

Indexer tous les fichiers `.txt` d'un dossier :

```powershell
python indexer.py chemin/du/dossier/
```

Indexer plusieurs fichiers ou dossiers :

```powershell
python indexer.py fichier1.txt fichier2.txt dossier/
```

Un cache différent peut être indiqué avec `--cache` :

```powershell
python indexer.py documents/alternatives --cache autre-corpus.json
```

### `app.py`

Interface graphique Streamlit permettant d'effectuer des recherches
(mode sémantique ou mode lexical) dans le corpus indexé.

```powershell
streamlit run app.py
```

### `tests/test_cosine.py`

Tests unitaires vérifiant le calcul de la similarité cosinus sur des vecteurs
simples calculables à la main.

```powershell
python -m unittest tests/test_cosine.py -v
```

### `benchmark.py`

Compare la recherche sémantique et la recherche lexicale sur 5 catégories de
requêtes (mots-clés exacts, synonymes, reformulation, hors corpus, ambiguïté)
et sauvegarde les résultats dans `results/benchmark.md` et
`results/benchmark.json`.

```powershell
python benchmark.py
```

### `lib_embedding_chrono.py`

Fichier de tests et de comparaison des temps d'exécution. Il compare la
similarité cosinus, le produit scalaire de vecteurs normalisés et la distance
euclidienne. Les mesures enregistrées sont dans `results/performance_benchmark.txt`.

```powershell
python lib_embedding_chrono.py
```
