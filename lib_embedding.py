import numpy as np
from openai import OpenAI

def similarite_cosinus(x, y):
    vec_x = np.array(x)
    vec_y = np.array(y)
    
    produit_scalaire = np.dot(vec_x, vec_y)
    
    norme_x = np.linalg.norm(vec_x)
    norme_y = np.linalg.norm(vec_y)

    if norme_x == 0 or norme_y == 0:
        return 0.0
        
    return produit_scalaire / (norme_x * norme_y)

def vectoriser(texte: str, type_contenu: str = "document") -> list[float]:
    """Transforme un texte en vecteur (embedding) avec le bon préfixe."""
    CLIENT = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    MODELE = "nomic-embed-text"
    
    # Ajout du préfixe selon le type de contenu
    if type_contenu == "document":
        texte_formate = f"search_document: {texte}"
    elif type_contenu == "query":
        texte_formate = f"search_query: {texte}"
    else:
        texte_formate = texte
        
    reponse = CLIENT.embeddings.create(model=MODELE, input=texte_formate)
    return reponse.data[0].embedding

def indexer(textes: list[str]) -> list[dict]:
    """Vectorise une liste de textes en documents prêts pour la recherche."""
    return [{"texte": t, "vecteur": vectoriser(t, type_contenu="document")} for t in textes]

def rechercher(question: str, corpus: list[dict], k: int = 3) -> list[dict]:
    """Classe les documents du corpus par similarité avec la question."""
    v_question = vectoriser(question, type_contenu="query")
    classes = sorted(
        corpus,
        key=lambda doc: similarite_cosinus(v_question, doc["vecteur"]),
        reverse=True,
    )
    return classes[:k]

if __name__ == "__main__":
    # Exemple d'utilisation
    corpus_brut = [
        # --- Thème 1 : Docker / Technique (Paraphrases et faux amis) ---
        "Comment puis-je conserver mes données Docker ?", 
        "Comment puis-je préserver les fichiers après la suppression d'un conteneur ?", # Paraphrase de la 1
        "Docker permet d'isoler les applications dans des conteneurs.", # Contexte général
        "Le docker est un outil utilisé pour décharger des navires dans le port.", # Faux ami (Docker vs docker)
        
        # --- Thème 2 : Cuisine ---
        "Comment faire un gâteau au chocolat ?",
        "La recette de la tarte aux pommes est délicieuse.",
        "Il faut faire fondre le beurre dans une poêle.", # Verbe "faire" + cuisine
        
        # --- Thème 3 : Astronomie / Science ---
        "Les trous noirs déforment l'espace-temps.",
        "La Terre tourne autour du Soleil en 365 jours.",
        
        # --- Thème 4 : Bruit total ---
        "Le joueur a marqué un but magnifique lors du match."
    ]
    corpus = indexer(corpus_brut)
    question = "Comment sauvegarder mes fichiers Docker ?"
    resultats = rechercher(question, corpus)
    
    print(f"Question: {question}")
    for i, doc in enumerate(resultats):
        score = similarite_cosinus(vectoriser(question, "query"), doc["vecteur"])
        print(f"Résultat {i+1} (Score: {score:.4f}): {doc['texte']}")