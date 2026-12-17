
import uuid
import chromadb
from sentence_transformers import SentenceTransformer
from pdf_processor import extract_pages, create_chunks
from llm import ask_qwen

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="documents")


def process_pdfs(pdf_files):

    # Clear old document chunks once before processing the new set
    if collection.count() > 0:
        old_ids = collection.get()["ids"]
        collection.delete(ids=old_ids)

    all_texts = []
    all_metadata = []
    all_ids = []

    for pdf_path, filename in pdf_files:

        pages = extract_pages(pdf_path)
        chunks = create_chunks(pages)

        for chunk in chunks:

            all_texts.append(chunk["text"])

            all_metadata.append({
                "page": chunk["page"],
                "filename": filename
            })

            all_ids.append(str(uuid.uuid4()))

    if not all_texts:
        raise ValueError("No readable text was found in the uploaded PDFs.")

    embeddings = model.encode(all_texts).tolist()

    collection.add(
        ids=all_ids,
        documents=all_texts,
        embeddings=embeddings,
        metadatas=all_metadata
    )

    return len(all_texts)


def answer_question(question, chat_history=None):

    total_chunks = collection.count()

    if total_chunks == 0:
        return "Please upload and process PDFs first.", []

    if chat_history is None:
        chat_history = []

    recent_history = chat_history[-4:]

    previous_questions = []

    for message in recent_history:
        if message["role"] == "user":
            previous_questions.append(message["content"])

    retrieval_query = " ".join(previous_questions + [question])

    question_vector = model.encode(retrieval_query).tolist()

    results = collection.query(
        query_embeddings=[question_vector],
        n_results=min(3, total_chunks)
    )

    retrieved_chunks = results["documents"][0]
    metadata = results["metadatas"][0]

    context = ""

    for chunk in retrieved_chunks:
        context += "\n" + chunk

    history_text = ""

    for message in recent_history:
        history_text += (
            message["role"] + ": " + message["content"] + "\n"
        )

    prompt = f"""
You are DocuMind, a document assistant.

Use only the information from the provided documents.
Use the previous conversation to understand follow-up questions.
Do not use outside knowledge.
If the answer is not available in the documents, say so clearly.
When comparing documents, explain which document supports each point.

Previous conversation:
{history_text}

Document information:
{context}

Current question:
{question}

Answer:
"""

    answer = ask_qwen(prompt)

    sources = []
    seen = set()

    for item in metadata:
        source = (item["filename"], item["page"])

        if source not in seen:
            sources.append({
                "filename": item["filename"],
                "page": item["page"]
            })
            seen.add(source)

    return answer, sources
