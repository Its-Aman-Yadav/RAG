import os
import re
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

# Load .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

embedding = OpenAIEmbeddings(
    model="text-embedding-ada-002",
    openai_api_key=OPENAI_API_KEY
)

def sanitize_collection_name(name: str) -> str:
    # Replace invalid chars with underscore
    sanitized = re.sub(r'[^a-zA-Z0-9._-]', '_', name)
    # Remove file extension
    sanitized = re.sub(r'\.[^.]+$', '', sanitized)
    return sanitized

def get_vector_store(file_name: str):
    sanitized_name = sanitize_collection_name(file_name)
    return Chroma(
        collection_name=sanitized_name,
        persist_directory="data/vectors",
        embedding_function=embedding,
    )

def store_embeddings(file_name: str, chunks: list):
    db = get_vector_store(file_name)  # automatically uses sanitized name
    db.add_texts(chunks)
    db.persist()
