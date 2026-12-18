from io import BytesIO
from pypdf import PdfReader

from config import CHUNK_SIZE, CHUNK_OVERLAP


def extract_text_from_pdfs(uploaded_files):
    documents = []

    for uploaded_file in uploaded_files:
        pdf_bytes = BytesIO(uploaded_file.getvalue())
        reader = PdfReader(pdf_bytes)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "page_content": text,
                    "metadata": {
                        "source": uploaded_file.name,
                        "page": page_number
                    }
                })

    return documents


def split_documents(documents):
    chunks = []

    for document in documents:
        text = document["page_content"]
        start = 0

        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "page_content": chunk_text,
                    "metadata": document["metadata"].copy()
                })

            if end >= len(text):
                break

            start = end - CHUNK_OVERLAP

    return chunks