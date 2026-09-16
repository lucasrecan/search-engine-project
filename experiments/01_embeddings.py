from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

model = "nomic-embed-text"

text = "How can I keep my Docker data?" # test avec une seul phrase

response = client.embeddings.create(
    input=text,
    model=model
)

vector = response.data[0].embedding

print("Dimension:", len(vector))
print("First 10 values:", vector[:10])