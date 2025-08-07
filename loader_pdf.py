# modules/loader.py

from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def load_and_split_pdf(pdf_path: str):
    """
    Loads a PDF and splits it into overlapping text chunks.
    Returns a list of LangChain Document objects.
    """
    print(f" Loading and splitting: {pdf_path}")
    
    loader = PyPDFLoader(pdf_path)
    pages = loader.load()

    # Split the loaded pages into chunks with overlap
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    
    chunks = splitter.split_documents(pages)

    print(f" Loaded {len(chunks)} chunks from PDF.")
    return chunks
