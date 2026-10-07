# search-engine-project
R5A12 - Modélisations mathématiques

## Etat du projet

### `embedding_simple.py`

Présente une représentation manuelle en trois dimensions avec des mots
simples. Les coordonnées et les axes sont définis directement dans le fichier
pour visualiser des groupes de mots et leurs relations.

```powershell
python embedding_simple.py
```

### `lib_embedding.py`

Contient les fonctions principales nécessaires pour faire de l'embedding :

- vectorisation avec le modèle `nomic-embed-text` ;
- calcul de similarité cosinus ;
- chargement et sauvegarde du cache ;
- indexation et recherche.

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

### `lib_embedding_chrono.py`

Fichier de tests et de comparaison des temps d'exécution. Il compare la
similarité cosinus, le produit scalaire de vecteurs normalisés et la distance
euclidienne.

```powershell
python lib_embedding_chrono.py
```

### `app.py`

Interface graphique Streamlit permettant d'effectuer des recherches simples
dans le corpus indexé.

```powershell
streamlit run app.py
```
