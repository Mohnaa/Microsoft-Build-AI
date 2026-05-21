import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

# Get existing collection
collection = client.get_collection(
    name="organizational_knowledge"
)

# User question
query = "Was ETL pipeline taught internally?"

# Convert question into embedding
query_embedding = model.encode(query).tolist()

# Perform semantic similarity search
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

# Print results
print("\nSemantic Search Results:\n")

for result in results["documents"][0]:
    print("-", result)