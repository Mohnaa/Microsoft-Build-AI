import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.create_collection(
    name="organizational_knowledge"
)

# Organizational knowledge chunks
documents = [
    "Snowflake ETL migration discussion",
    "Kafka ingestion pipeline architecture",
    "Airflow DAG optimization KT session",
    "Data warehouse scaling discussion",
    "Python backend API implementation"
]

# Generate embeddings and store them
for index, doc in enumerate(documents):

    embedding = model.encode(doc).tolist()

    collection.add(
        documents=[doc],
        embeddings=[embedding],
        ids=[str(index)]
    )

print("Embeddings stored successfully.")