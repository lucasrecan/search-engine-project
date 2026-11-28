# search-engine-project
R5A12 - Modélisations mathématiques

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

### `benchmark_section4.py`

Compare la recherche sémantique et la recherche lexicale sur 5 catégories de
requêtes (mots-clés exacts, synonymes, reformulation, hors corpus, ambiguïté)
et sauvegarde les résultats dans `results/benchmark_section4.md` et
`results/benchmark_section4.json`.

```powershell
python benchmark_section4.py
```

### `lib_embedding_chrono.py`

Fichier de tests et de comparaison des temps d'exécution. Il compare la
similarité cosinus, le produit scalaire de vecteurs normalisés et la distance
euclidienne. Les mesures enregistrées sont dans `results/performance_benchmark.txt`.

```powershell
python lib_embedding_chrono.py
```
