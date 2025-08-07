# modules/embedder.py

from langchain.vectorstores import Chroma
from langchain.schema import Document
from langchain.embeddings import HuggingFaceEmbeddings
import os

# Chroma DB directory
CHROMA_PATH = "chroma_store"

# Initialize Hugging Face Embedding Model (local, no API required)
embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"  # You can also try others like 'paraphrase-MiniLM-L3-v2'
)

def embed_chunks(chunks: list[Document]):
    """
    Takes in LangChain documents (chunks), embeds them using Hugging Face,
    and stores in persistent Chroma vector store.
    """
    print(f" Embedding {len(chunks)} chunks using Hugging Face...")

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )

    vectorstore.add_documents(chunks)
    vectorstore.persist()

    print(" Chunks embedded and stored successfully in Chroma.")
