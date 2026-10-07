import numpy as np
from openai import OpenAI
import json
import os
import time
from contextlib import contextmanager
from documents import corpus

@contextmanager
def chrono(label: str):
    """Mesure et affiche le temps d'exécution d'un bloc."""
    t0 = time.perf_counter()
    yield
    dt = time.perf_counter() - t0
    print(f"[chrono] {label:<40} {dt*1000:8.2f} ms")



def similarite_cosinus(x, y):
    vec_x = np.array(x)
    vec_y = np.array(y)
    produit_scalaire = np.dot(vec_x, vec_y)
    norme_x = np.linalg.norm(vec_x)
    norme_y = np.linalg.norm(vec_y)
    if norme_x == 0 or norme_y == 0:
        return 0.0
    return produit_scalaire / (norme_x * norme_y)


def normaliser_vecteur(vecteur):
    """Ramène un vecteur à une norme de 1."""
    vec = np.asarray(vecteur, dtype=np.float32)
    norme = np.linalg.norm(vec)
    if norme == 0:
        return vec.tolist()
    return (vec / norme).tolist()


def distance_euclidienne(x, y):
    """Calcule la distance euclidienne entre deux vecteurs."""
    vec_x = np.asarray(x, dtype=np.float32)
    vec_y = np.asarray(y, dtype=np.float32)
    return float(np.linalg.norm(vec_x - vec_y))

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


def normaliser_cache(cache: dict) -> dict:
    """Normalise une copie du cache sans modifier les vecteurs originaux."""
    return {
        texte: normaliser_vecteur(vecteur)
        for texte, vecteur in cache.items()
    }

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
    """Recherche de référence avec une similarité cosinus complète."""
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


def rechercher_vecteurs_normalises(
    client: OpenAI,
    question: str,
    cache_normalise: dict,
    k: int = 3,
) -> list[dict]:
    """Recherche optimisée par produit scalaire de vecteurs normalisés."""
    with chrono("recherche optimisée: vectorisation requête"):
        v_question = np.asarray(vectoriser(client, question, "query"), dtype=np.float32)
        norme_question = np.linalg.norm(v_question)
        if norme_question == 0:
            return []
        v_question = v_question / norme_question

    textes = list(cache_normalise.keys())
    matrice = np.asarray(list(cache_normalise.values()), dtype=np.float32)

    with chrono(f"recherche optimisée: produit scalaire sur {len(textes)} docs"):
        scores = matrice @ v_question

    with chrono("recherche optimisée: argsort"):
        indices = np.argsort(scores)[::-1][:k]

    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
    ]


def rechercher_distance_euclidienne(
    client: OpenAI,
    question: str,
    cache: dict,
    k: int = 3,
) -> list[dict]:
    """Recherche les vecteurs les plus proches avec une distance euclidienne."""
    with chrono("recherche euclidienne: vectorisation requête"):
        v_question = np.asarray(vectoriser(client, question, "query"), dtype=np.float32)

    textes = list(cache.keys())
    matrice = np.asarray(list(cache.values()), dtype=np.float32)

    with chrono(f"recherche euclidienne: distances sur {len(textes)} docs"):
        distances = np.linalg.norm(matrice - v_question, axis=1)

    with chrono("recherche euclidienne: argsort"):
        indices = np.argsort(distances)[:k]

    return [
        {"texte": textes[i], "distance": float(distances[i])}
        for i in indices
    ]



if __name__ == "__main__":
    with chrono("création du client OpenAI"):
        client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    
    chemin_cache = "corpus.json"
    
    with chrono("chargement du cache JSON"):
        cache = charger_cache(chemin_cache)
    
    with chrono("indexation (appels Ollama inclus)"):
        cache = indexer(client, corpus.corpus_brut, cache)

    with chrono("normalisation des vecteurs du cache"):
        cache_normalise = normaliser_cache(cache)
    
    with chrono("sauvegarde du cache JSON"):
        sauvegarder_cache(cache, chemin_cache)
    
    question = "Comment sauvegarder mes fichiers Docker ?"
    print(f"\nQuestion: {question}")
    
    with chrono("recherche cosinus (total)"):
        resultats_cosinus = rechercher(client, question, cache)

    with chrono("recherche produit scalaire (total)"):
        resultats_normalises = rechercher_vecteurs_normalises(
            client,
            question,
            cache_normalise,
        )

    with chrono("recherche euclidienne (total)"):
        resultats_euclidien = rechercher_distance_euclidienne(
            client,
            question,
            cache,
        )

    classement_cosinus = [doc["texte"] for doc in resultats_cosinus]
    classement_normalise = [doc["texte"] for doc in resultats_normalises]
    classement_euclidien = [doc["texte"] for doc in resultats_euclidien]
    print(f"\nCosinus / produit scalaire identiques : {classement_cosinus == classement_normalise}")
    print(f"Cosinus / euclidienne identiques : {classement_cosinus == classement_euclidien}")
    
    print()
    for i, doc in enumerate(resultats_normalises):
        print(f"Résultat {i+1} (Score: {doc['score']:.4f}): {doc['texte']}")

    print("\nRésultats euclidiens :")
    for i, doc in enumerate(resultats_euclidien):
        print(f"Résultat {i+1} (Distance: {doc['distance']:.4f}): {doc['texte']}")