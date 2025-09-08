# ingest.py
import os
from pathlib import Path
from typing import List

import fitz  # pip install pymupdf
from tqdm import tqdm

from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import SentenceTransformerEmbeddings
from langchain.vectorstores import Chroma


BOOKS_DIR = Path("books")
PERSIST_DIR = "chroma_db"
EMB_MODEL = "all-MiniLM-L6-v2"


def extract_text_from_pdf(path: Path) -> List[dict]:
    """Return list of dicts: {page_num, text}"""
    doc = fitz.open(path)
    pages = []
    for i, page in enumerate(doc):
        text = page.get_text().strip()
        if text:
            pages.append({"page": i + 1, "text": text})
        else:
            # page may be scanned (no text). Add OCR fallback here if needed.
            pass
    return pages


def ingest_books():
    docs = []
    for pdf_path in BOOKS_DIR.glob("*.pdf"):
        print("Processing:", pdf_path)
        pages = extract_text_from_pdf(pdf_path)
        for p in pages:
            metadata = {
                "source": pdf_path.name,
                "page": p["page"],
            }
            docs.append(Document(page_content=p["text"], metadata=metadata))

    print(f"Loaded {len(docs)} page-documents. Now chunking...")

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    split_docs = splitter.split_documents(docs)
    print(f"After chunking: {len(split_docs)} chunks")


    embeddings = SentenceTransformerEmbeddings(model_name=EMB_MODEL)

    vectordb = Chroma.from_documents(
        split_docs,
        embeddings,
        persist_directory=PERSIST_DIR,
        collection_name="books_collection",
    )

    vectordb.persist()

    print("Ingestion complete. Chroma DB persisted to:", PERSIST_DIR)


if __name__ == "__main__":
    ingest_books()
