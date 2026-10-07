import streamlit as st
import numpy as np
from openai import OpenAI

# Import de vos fonctions existantes
from lib_embedding import (
    similarite_cosinus,
    vectoriser,
    charger_cache,
    sauvegarder_cache,
    indexer,
    recherche_lexicale,
)

# ---------------------------------------------------------------------------
# Configuration de la page
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Moteur de recherche",
    page_icon="🔍",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Chargement du modèle et du corpus (mis en cache Streamlit)
# ---------------------------------------------------------------------------
@st.cache_resource
def get_client():
    """Client Ollama, créé une seule fois."""
    return OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

@st.cache_data
def get_corpus(chemin: str = "corpus.json"):
    """
    Charge le corpus depuis le cache JSON.
    Si le cache est vide, retourne un dict vide (il faudra lancer
    lib_embedding.py au moins une fois pour le créer).
    """
    return charger_cache(chemin)

# ---------------------------------------------------------------------------
# Fonction de recherche vectorisée
# ---------------------------------------------------------------------------
def rechercher_top_k(client, question: str, corpus: dict, k: int = 10):
    """
    Retourne les k documents les plus proches de la question.
    Utilise un produit matriciel pour calculer toutes les similarités
    d'un coup, au lieu d'une boucle Python.
    """
    if not corpus:
        return []

    # 1. Vectoriser la question
    v_question = np.array(vectoriser(client, question, "query"), dtype=np.float32)

    # 2. Construire la matrice des documents et la normaliser
    textes = list(corpus.keys())
    matrice = np.array([corpus[t] for t in textes], dtype=np.float32)
    normes = np.linalg.norm(matrice, axis=1, keepdims=True)
    normes[normes == 0] = 1.0
    matrice_norm = matrice / normes

    # 3. Normaliser la question
    norme_q = np.linalg.norm(v_question)
    if norme_q == 0:
        return []
    v_question_norm = v_question / norme_q

    # 4. Calcul de toutes les similarités cosinus d'un coup
    scores = matrice_norm @ v_question_norm

    # 5. Trier et prendre les k meilleurs
    indices = np.argsort(scores)[::-1][:k]

    return [
        {"texte": textes[i], "score": float(scores[i])}
        for i in indices
    ]

# ---------------------------------------------------------------------------
# Initialisation
# ---------------------------------------------------------------------------
client = get_client()
corpus = get_corpus()

# Sidebar (doit être définie avant l'interface principale pour utiliser ses variables)
with st.sidebar:
    st.header("Paramètres")
    type_recherche = st.radio(
        "Type de recherche",
        ["Sémantique (embedding)", "Lexicale (Mots-clés)"]
    )
    k = st.slider("Nombre de résultats", min_value=1, max_value=20, value=10)
    st.metric("Documents indexés", len(corpus))
    if st.button("Vider le cache Streamlit"):
        st.cache_data.clear()
        st.rerun()

# ---------------------------------------------------------------------------
# Interface principale
# ---------------------------------------------------------------------------
if type_recherche == "Sémantique (embedding)":
    st.title("Recherche sémantique")
    st.caption("Le moteur calcule la similarité cosinus entre le vecteur de votre question et les vecteurs du corpus.")
else:
    st.title("Recherche lexicale")
    st.caption("Le moteur cherche uniquement les mots exacts présents dans votre question.")

# Avertissement si le corpus est vide
if not corpus:
    st.warning(
        "Le corpus est vide. Lancez d'abord `lib_embedding.py` "
        "pour indexer et créer `corpus.json`."
    )
    st.stop()

# Champ de saisie
question = st.text_input(
    "Votre question",
    placeholder="Ex: Comment sauvegarder mes fichiers Docker ?",
)

# Bouton de recherche
if st.button("Rechercher", type="primary") and question.strip():
    if type_recherche == "Sémantique (embedding)":
        with st.spinner("Recherche sémantique en cours..."):
            resultats = rechercher_top_k(client, question, corpus, k=k)
    else:
        with st.spinner("Recherche lexicale en cours..."):
            resultats = recherche_lexicale(question, corpus, k=k)

    if not resultats:
        st.error("Aucun résultat trouvé.")
    else:
        st.subheader(f"Top {len(resultats)} résultats")
        for i, doc in enumerate(resultats, start=1):
            with st.container(border=True):
                col1, col2 = st.columns([5, 1])
                with col1:
                    st.markdown(f"**{i}. {doc['texte']}**")
                with col2:
                    if type_recherche == "Sémantique (embedding)":
                        st.metric("Score", f"{doc['score']:.3f}")
                        st.progress(min(max(doc["score"], 0.0), 1.0))
                    else:
                        st.metric("Mots en commun", f"{int(doc['score'])}")