
import chromadb
from sentence_transformers import SentenceTransformer
from pdf_processor import extract_pages, create_chunks

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create a collection
collection = client.get_or_create_collection(name="documents")

# Read PDF and create chunks
pages = extract_pages("documents/sample.pdf")
chunks = create_chunks(pages)

# Generate embeddings for chunks
texts = [chunk["text"] for chunk in chunks]
embeddings = model.encode(texts).tolist()

# Store chunks, embeddings and page numbers
collection.add(
    ids=[str(i) for i in range(len(chunks))],
    documents=texts,
    embeddings=embeddings,
    metadatas=[{"page": chunk["page"]} for chunk in chunks]
)

print("Stored", len(chunks), "chunks in ChromaDB!")
