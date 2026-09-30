import numpy as np
from openai import OpenAI

def similarite_cosinus_numpy(x, y):
    vec_x = np.array(x)
    vec_y = np.array(y)
    
    produit_scalaire = np.dot(vec_x, vec_y)
    
    norme_x = np.linalg.norm(vec_x)
    norme_y = np.linalg.norm(vec_y)

    if norme_x == 0 or norme_y == 0:
        return 0.0
        
    return produit_scalaire / (norme_x * norme_y)

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

model = "nomic-embed-text"

texts = [ 
    "How can I keep my Docker data?", 
    "How can i preserve files after a container is deleted?",
    "How do i make a chocolate cake?"
]

documents = {}
for text in texts :
    response = client.embeddings.create(
        input=text,
        model=model
    )

    vector = response.data[0].embedding

    documents[text] = vector
    print("\nText: ", text)
    print("Dimension:", len(vector))
    print("First 10 values:", vector[:10])  


print("\nSimilarité cosinus entre les documents :")
for i, (text1, vec1) in enumerate(documents.items()):
    for j, (text2, vec2) in enumerate(documents.items()):
        if i < j:
            sim = similarite_cosinus_numpy(vec1, vec2)
            print(f"Similarité entre '{text1}' et '{text2}': {sim:.4f}")