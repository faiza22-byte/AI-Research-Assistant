# modules/rag_qa.py

import os
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Constants
CHROMA_PATH = "chroma_store"

# Initialize embedding model (Local: Hugging Face)
embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Initialize Gemini LLM (Still using Gemini for answering)
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash-latest",
    temperature=0.2
)

def run_qa(question: str) -> str:
    """
    Answer a question using documents stored in Chroma DB with Gemini LLM
    and Hugging Face local embeddings.
    """
    try:
        vectordb = Chroma(
            persist_directory=CHROMA_PATH,
            embedding_function=embedding_model
        )

        retriever = vectordb.as_retriever(search_kwargs={"k": 5})
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            return_source_documents=False
        )

        print(f"Gemini answering: {question}")
        return qa_chain.run(question)

    except Exception as e:
        print(f" Gemini QA Error: {e}")
        return "An error occurred while answering the question with Gemini."
