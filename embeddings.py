
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample text
sentences = [
    "RAG combines retrieval and generation.",
    "Embeddings convert text into numerical vectors.",
    "ChromaDB stores and searches vectors."
]

# Convert sentences into embeddings
vectors = model.encode(sentences)

# Display results
print("Number of sentences:", len(sentences))
print("Embedding dimensions:", vectors.shape)

print("\nFirst sentence:")
print(sentences[0])

print("\nIts embedding:")
print("First 10 values:", vectors[0][:10])
print("Vector length:", len(vectors[0]))
