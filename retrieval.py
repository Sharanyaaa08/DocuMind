
import chromadb
from sentence_transformers import SentenceTransformer

# Load the same embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to existing ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(name="documents")

# Ask a question
question = input("Ask a question about your PDF: ")

# Convert question into an embedding
question_vector = model.encode(question).tolist()

# Search ChromaDB
results = collection.query(
    query_embeddings=[question_vector],
    n_results=min(3, collection.count())
)

# Display retrieved chunks
for i in range(len(results["documents"][0])):
    print("\nResult", i + 1)
    print("Page:", results["metadatas"][0][i]["page"])
    print("Text:", results["documents"][0][i])
    print("Distance:", results["distances"][0][i])
