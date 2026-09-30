import numpy as np
from openai import OpenAI
import json
import os
import time
from contextlib import contextmanager

# ---------------------------------------------------------------------------
# Utilitaire de chronométrage
# ---------------------------------------------------------------------------
@contextmanager
def chrono(label: str):
    """Mesure et affiche le temps d'exécution d'un bloc."""
    t0 = time.perf_counter()
    yield
    dt = time.perf_counter() - t0
    print(f"[chrono] {label:<40} {dt*1000:8.2f} ms")

# ---------------------------------------------------------------------------
# Fonctions métier
# ---------------------------------------------------------------------------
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
    if not os.path.exists(chemin):
        return {}
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)

def sauvegarder_cache(cache: dict, chemin: str) -> None:
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)

def indexer(client: OpenAI, textes: list[str], cache: dict) -> dict:
    """Vectorise les textes absents du cache, avec timing par texte."""
    a_vectoriser = [t for t in textes if t not in cache]
    deja_en_cache = len(textes) - len(a_vectoriser)
    print(f"[indexer] {len(a_vectoriser)} à vectoriser, {deja_en_cache} déjà en cache.")
    
    t_total = 0.0
    for t in a_vectoriser:
        t0 = time.perf_counter()
        cache[t] = vectoriser(client, t, "document")
        dt = time.perf_counter() - t0
        t_total += dt
        print(f"    - {dt*1000:6.1f} ms  {t[:60]}")
    if a_vectoriser:
        print(f"[indexer] Temps moyen par appel Ollama : {(t_total/len(a_vectoriser))*1000:.1f} ms")
    return cache

def rechercher(client: OpenAI, question: str, cache: dict, k: int = 3) -> list[dict]:
    """Recherche avec timing détaillé par étape."""
    with chrono("recherche: vectorisation requête"):
        v_question = vectoriser(client, question, "query")
    
    textes = list(cache.keys())
    vecteurs = list(cache.values())
    
    with chrono(f"recherche: similarité sur {len(textes)} docs"):
        scores = np.array([
            similarite_cosinus(v_question, v) for v in vecteurs
        ])
    
    with chrono("recherche: argsort"):
        indices = np.argsort(scores)[::-1][:k]
    
    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
    ]

# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    with chrono("création du client OpenAI"):
        client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    
    corpus_brut = [
        "Comment puis-je conserver mes données Docker ?",
        "Comment puis-je préserver les fichiers après la suppression d'un conteneur ?",
        "Docker permet d'isoler les applications dans des conteneurs.",
        "Le docker est un outil utilisé pour décharger des navires dans le port.",
        "Comment faire un gâteau au chocolat ?",
        "La recette de la tarte aux pommes est délicieuse.",
        "Il faut faire fondre le beurre dans une poêle.",
        "Les trous noirs déforment l'espace-temps.",
        "La Terre tourne autour du Soleil en 365 jours.",
        "Le joueur a marqué un but magnifique lors du match."
    ]
    
    chemin_cache = "corpus.json"
    
    with chrono("chargement du cache JSON"):
        cache = charger_cache(chemin_cache)
    
    with chrono("indexation (appels Ollama inclus)"):
        cache = indexer(client, corpus_brut, cache)
    
    with chrono("sauvegarde du cache JSON"):
        sauvegarder_cache(cache, chemin_cache)
    
    question = "Comment sauvegarder mes fichiers Docker ?"
    print(f"\nQuestion: {question}")
    
    with chrono("recherche (total)"):
        resultats = rechercher(client, question, cache)
    
    print()
    for i, doc in enumerate(resultats):
        print(f"Résultat {i+1} (Score: {doc['score']:.4f}): {doc['texte']}")