import numpy as np
import openai as OpenAI

def similarite_cosinus(x, y):
    vec_x = np.array(x)
    vec_y = np.array(y)
    
    produit_scalaire = np.dot(vec_x, vec_y)
    
    norme_x = np.linalg.norm(vec_x)
    norme_y = np.linalg.norm(vec_y)

    if norme_x == 0 or norme_y == 0:
        return 0.0
        
    return produit_scalaire / (norme_x * norme_y)

def vectoriser(texte: str) -> list[float]:
    """Transforme un texte en vecteur (embedding)."""
    CLIENT = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    MODELE = "nomic-embed-text"
    reponse = CLIENT.embeddings.create(model=MODELE, input=texte)
    return reponse.data[0].embedding

def indexer(textes: list[str]) -> list[dict]:
    """Vectorise une liste de textes en documents prêts pour la recherche."""
    return [{"texte": t, "vecteur": vectoriser(t)} for t in textes]

def rechercher(question: str, corpus: list[dict], k: int = 3) -> list[dict]:
    """Classe les documents du corpus par similarité avec la question."""
    v_question = vectoriser(question)
    classes = sorted(
        corpus,
        key=lambda doc: similarite_cosinus(v_question, doc["vecteur"]),
        reverse=True,
    )
    return classes[:k]


if __name__ == "__main__":
    # Exemple d'utilisation
    corpus = indexer([
        "Comment puis-je conserver mes données Docker ?",
        "Comment puis-je préserver les fichiers après la suppression d'un conteneur ?",
        "Comment faire un gâteau au chocolat ?"
    ])
    
    question = "Comment sauvegarder mes fichiers Docker ?"
    resultats = rechercher(question, corpus)
    
    print(f"Question: {question}")
    for i, doc in enumerate(resultats):
        print(f"Résultat {i+1}: {doc['texte']}")