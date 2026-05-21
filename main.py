import chromadb
from sentence_transformers import SentenceTransformer
from fastapi import FastAPI

from database import SessionLocal
from search import search_knowledge

app = FastAPI()

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Open existing collection
collection = client.get_collection(
    name="organizational_knowledge"
)


@app.get("/")
def home():
    return {
        "message": "AI Work Memory Engine Running"
    }


# Existing PostgreSQL keyword search
@app.get("/search")
def search(query: str):

    db = SessionLocal()

    results = search_knowledge(db, query)

    response = []

    for item in results:
        response.append({
            "source": item.source,
            "author": item.author,
            "channel": item.channel,
            "content": item.content,
            "timestamp": item.timestamp
        })

    db.close()

    return response


# NEW Semantic AI Search
@app.get("/semantic-search")
def semantic_search(query: str):

    # Convert query into embedding
    query_embedding = model.encode(query).tolist()

    # Perform semantic retrieval
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return {
        "query": query,
        "semantic_results": results["documents"][0]
    }