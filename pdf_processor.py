
import fitz

def extract_pages(pdf_path):
    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        page_text = page.get_text()

        if page_text.strip():
            pages.append({
                "page": page_number,
                "text": page_text
            })

    document.close()
    return pages


def create_chunks(pages, chunk_size=800, overlap=150):
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "page": page["page"]
                })

            if end >= len(text):
                break

            start = end - overlap

    return chunks


pages = extract_pages("documents/sample.pdf")

chunks = create_chunks(pages)

print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:3]):
    print("\nChunk", i + 1)
    print("Page:", chunk["page"])
    print(chunk["text"])
