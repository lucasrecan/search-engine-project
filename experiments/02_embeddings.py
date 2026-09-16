from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

model = "nomic-embed-text"

# tests with several sentences
texts = [ 
    "How can I keep my Docker data?", 
    "How can i preserve files after a container is deleted?",
    "How do i make a chocolate cake?"
]

for text in texts :
    response = client.embeddings.create(
        input=text,
        model=model
    )

    vector = response.data[0].embedding

    print("\nText: ", text)
    print("Dimension:", len(vector))
    print("First 10 values:", vector[:10])  

