import numpy as np
from openai import OpenAI
import json
import os
from pathlib import Path
import re
from documents import corpus

def similarite_cosinus(x, y):
    vec_x = np.array(x)
    vec_y = np.array(y)
    produit_scalaire = np.dot(vec_x, vec_y)
    norme_x = np.linalg.norm(vec_x)
    norme_y = np.linalg.norm(vec_y)
    if norme_x == 0 or norme_y == 0:
        return 0.0
    return produit_scalaire / (norme_x * norme_y)

def vectoriser(client: OpenAI, texte: str, type_contenu: str = "document") -> list[float]:
    """Transforme un texte en vecteur (embedding) avec le bon préfixe."""
    MODELE = "nomic-embed-text"
    if type_contenu == "document":
        texte_formate = f"search_document: {texte}"
    elif type_contenu == "query":
        texte_formate = f"search_query: {texte}"
    else:
        texte_formate = texte
    reponse = client.embeddings.create(model=MODELE, input=texte_formate)
    return reponse.data[0].embedding

def charger_cache(chemin: str) -> dict:
    """Charge le cache {texte: vecteur} depuis un fichier JSON, ou {} s'il n'existe pas."""
    if not os.path.exists(chemin):
        return {}
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)

def sauvegarder_cache(cache: dict, chemin: str) -> None:
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)

def charger_textes(sources: list[str]) -> list[str]:
    """Lit les fichiers fournis et développe les dossiers en fichiers .txt."""
    textes = []
    for source in sources:
        chemin = Path(source)
        if chemin.is_dir():
            fichiers = sorted(chemin.rglob("*.txt"))
            textes.extend(fichier.read_text(encoding="utf-8") for fichier in fichiers)
        elif chemin.is_file():
            textes.append(chemin.read_text(encoding="utf-8"))
        else:
            textes.append(source)
    return textes


def indexer(client: OpenAI, textes: list[str], cache: dict) -> dict:
    """Vectorise les textes ou sources absents du cache et met à jour le cache."""
    textes = charger_textes(textes)
    nouveaux = 0
    for t in textes:
        if t not in cache:
            cache[t] = vectoriser(client, t, "document")
            nouveaux += 1
    print(f"{nouveaux} nouveau(x) texte(s) vectorisé(s), {len(textes) - nouveaux} déjà en cache.")
    return cache

def rechercher(client: OpenAI, question: str, cache: dict, k: int = 3) -> list[dict]:
    """Classe les textes du cache par similarité avec la question."""
    v_question = vectoriser(client, question, "query")
    textes = list(cache.keys())
    scores = np.array([
        similarite_cosinus(v_question, cache[t]) for t in textes
    ])
    indices = np.argsort(scores)[::-1][:k]
    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
    ]

def rechercher_top_k(client: OpenAI, question: str, corpus: dict, k: int = 10):
    """
    Retourne les k documents les plus proches de la question.
    Utilise un produit matriciel pour calculer toutes les similarités
    d'un coup, au lieu d'une boucle Python.
    """
    if not corpus:
        return []

    v_question = np.array(vectoriser(client, question, "query"), dtype=np.float32)

    textes = list(corpus.keys())
    matrice = np.array([corpus[t] for t in textes], dtype=np.float32)
    normes = np.linalg.norm(matrice, axis=1, keepdims=True)
    normes[normes == 0] = 1.0
    matrice_norm = matrice / normes

    # Normaliser la question
    norme_q = np.linalg.norm(v_question)
    if norme_q == 0:
        return []
    v_question_norm = v_question / norme_q

    # Calcul de toutes les similarités cosinus d'un coup
    scores = matrice_norm @ v_question_norm

    indices = np.argsort(scores)[::-1][:k]

    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
    ]

def recherche_lexicale(question: str, corpus: dict, k: int = 10) -> list[dict]:
    """Recherche basique par mots-clés (lexicale)."""
    mots_question = set(re.findall(r'\w+', question.lower()))
    
    if not mots_question:
        return []

    scores = []
    textes = list(corpus.keys())
    
    for texte in textes:
        mots_doc = set(re.findall(r'\w+', texte.lower()))
        score = len(mots_question.intersection(mots_doc))
        scores.append(score)
        
    scores = np.array(scores)
    indices = np.argsort(scores)[::-1][:k]
    
    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
        if scores[i] > 0
    ]

if __name__ == "__main__":
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    
    chemin_cache = "corpus.json"
    cache = charger_cache(chemin_cache)
    cache = indexer(client, corpus.corpus_brut, cache)
    sauvegarder_cache(cache, chemin_cache)
    
    question = "Comment sauvegarder mes fichiers Docker ?"
    print(f"\nQuestion: {question}")
    resultats = rechercher(client, question, cache)
    for i, doc in enumerate(resultats):
        print(f"Résultat {i+1} (Score: {doc['score']:.4f}): {doc['texte']}")