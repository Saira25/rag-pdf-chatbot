"""
extract_and_chunk.py
--------------------
This script prepares documents for a Retrieval-Augmented Generation (RAG) pipeline.

Steps performed:
1. Load and extract text from all PDFs in the 'docs/' folder.
2. Split the text into smaller overlapping chunks.
3. Generate embeddings for each chunk using a SentenceTransformer model.
4. Build a FAISS index for efficient similarity search.
5. Save both the chunks and the FAISS index to disk for later retrieval.

Usage:
    python extract_and_chunk.py
"""

import os
import pickle
import faiss
from sentence_transformers import SentenceTransformer
from PyPDF2 import PdfReader

# ---------- CONFIG ----------
DOCS_FOLDER = "docs"                      # Folder containing all PDF documents
CHUNKS_PICKLE_PATH = "chunks.pkl"         # File to save text chunks
CHUNKS_INDEX_PATH = "chunks.index"        # File to save FAISS index
EMBEDDING_MODEL_NAME = "D:/models/all-MiniLM-L6-v2"  # Path to local embedding model

CHUNK_SIZE = 500     # Characters per chunk
CHUNK_OVERLAP = 50   # Overlap between chunks for context preservation


def load_pdfs(folder_path: str):
    """
    Reads all PDF files from a given folder and extracts text.

    Args:
        folder_path (str): Path to the folder containing PDF files.

    Returns:
        list[str]: A list of extracted text strings (one per page).
    """
    texts = []
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):  # Only process PDFs
            path = os.path.join(folder_path, file)
            reader = PdfReader(path)
            for page in reader.pages:
                texts.append(page.extract_text() or "")
    return texts


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50):
    """
    Splits long text into smaller overlapping chunks.

    Example:
        With chunk_size=500 and overlap=50:
        chunks = text[0:500], text[450:950], text[900:1400], ...

    Args:
        text (str): The input text to split.
        chunk_size (int): Maximum characters in each chunk.
        overlap (int): Number of overlapping characters between chunks.

    Returns:
        list[str]: List of text chunks.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


# ---------- MAIN SCRIPT ----------
if __name__ == "__main__":
    print("[1/5] Loading embedding model...")
    model = SentenceTransformer(EMBEDDING_MODEL_NAME, device="cpu", local_files_only=True)

    print("[2/5] Extracting text from PDFs...")
    docs = load_pdfs(DOCS_FOLDER)

    print("[3/5] Splitting text into chunks...")
    chunks = []
    for doc in docs:
        chunks.extend(chunk_text(doc, CHUNK_SIZE, CHUNK_OVERLAP))
    print(f"   → Total chunks created: {len(chunks)}")

    print("[4/5] Generating embeddings for chunks...")
    embeddings = model.encode(chunks, show_progress_bar=True)

    print("[5/5] Building FAISS index...")
    dim = embeddings.shape[1]                    # Vector dimension
    index = faiss.IndexFlatL2(dim)               # Use Euclidean distance metric
    index.add(embeddings)

    # Save chunks
    with open(CHUNKS_PICKLE_PATH, "wb") as f:
        pickle.dump(chunks, f)

    # Save FAISS index
    faiss.write_index(index, CHUNKS_INDEX_PATH)

    print("✅ Finished! Chunks and FAISS index saved successfully.")
