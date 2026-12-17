\# DocuMind – Local RAG-Based Document Assistant



DocuMind is a local Retrieval-Augmented Generation (RAG) application that allows users to upload multiple PDF documents, ask questions across them, and get answers based on the uploaded content.



It also displays source references, including the document name and page number, so users can check where the information came from.



\## Features



\- Upload and process multiple PDF documents.

\- Extract text and split it into smaller chunks.

\- Generate embeddings using Sentence Transformers.

\- Store document chunks and embeddings in ChromaDB.

\- Retrieve relevant information using semantic search.

\- Generate answers using a locally running Qwen3 model.

\- Ask follow-up questions in a conversation.

\- View source document names and page references.

\- Preview the referenced PDF pages.



\## Tech Stack



\- Python

\- Streamlit

\- PyMuPDF

\- Sentence Transformers

\- ChromaDB

\- Ollama

\- Qwen3:4b



\## How It Works



1\. PDFs are uploaded through the Streamlit interface.

2\. PyMuPDF extracts text from the documents.

3\. Extracted text is divided into smaller chunks with overlap.

4\. Sentence Transformers converts the chunks into embeddings.

5\. ChromaDB stores the embeddings, text and metadata.

6\. When a question is asked, semantic search retrieves relevant chunks.

7\. The retrieved context is passed to Qwen3 through Ollama.

8\. The generated answer and source references are displayed in the application.



\## Setup and Run



\### 1. Clone the repository



```bash

git clone YOUR\_REPOSITORY\_URL

cd DocuMind

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows:



```powershell

.venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Set up Ollama



Install Ollama and download the model:



```bash

ollama pull qwen3:4b

```



Make sure Ollama is running.



\### 5. Run the application



```bash

streamlit run app.py

```



\## Future Improvements



\- Hybrid search combining semantic and keyword retrieval.

\- RAG evaluation and retrieval quality improvements.

\- Support for more document formats.



\## Learning Outcome



Built as a hands-on project while learning about LLMs and Retrieval-Augmented Generation. This project helped me understand how embeddings, vector databases, semantic retrieval and local LLM inference work together in a practical application.

