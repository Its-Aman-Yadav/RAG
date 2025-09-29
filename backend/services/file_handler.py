import fitz  # PyMuPDF
from langchain.text_splitter import RecursiveCharacterTextSplitter
from services.vector_store import store_embeddings

def process_pdf(file_path: str, file_name: str):
    # Extract text
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text("text")

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.split_text(text)

    # Store embeddings
    store_embeddings(file_name, chunks)
