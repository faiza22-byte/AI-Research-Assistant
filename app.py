# app.py

import os
import streamlit as st
from modules.fetch_arxiv import fetch_papers_by_keyword, fetch_paper_by_id
from modules.loader_pdf import load_and_split_pdf
from modules.embed_stores import embed_chunks
from modules.rag_qa import run_qa

st.set_page_config(page_title="AI Research Assistant", layout="centered")
st.title(" AI Research Assistant")
st.markdown("Ask questions about AI/ML research papers using LangChain + RAG")

# Step 1: Select input method
option = st.radio(" Choose how to fetch your paper:", [
    "Search arXiv by Keyword",
    "Fetch by arXiv ID or Link",
    "Upload Your Own PDF"
])

if option == "Search arXiv by Keyword":
    keyword = st.text_input("Enter a topic or keyword (e.g., 'transformer compression'):")
    if st.button("Fetch Papers"):
        papers = fetch_papers_by_keyword(keyword)
        for paper in papers:
            st.markdown(f"**{paper['title']}**")
            st.write(paper["summary"])
            st.write("Saved to:", paper["path"])
            chunks = load_and_split_pdf(paper["path"])
            embed_chunks(chunks)

elif option == "Fetch by arXiv ID or Link":
    arxiv_id = st.text_input("🔗 Enter arXiv ID or full URL:")
    if st.button("Fetch Paper"):
        paper = fetch_paper_by_id(arxiv_id)
        if paper:
            st.markdown(f"**{paper['title']}**")
            st.write(paper["summary"])
            st.write(" Saved to:", paper["path"])
            chunks = load_and_split_pdf(paper["path"])
            embed_chunks(chunks)

elif option == "Upload Your Own PDF":
    uploaded_file = st.file_uploader(" Upload a research paper", type=["pdf"])
    if uploaded_file:
        path = os.path.join("data/uploaded", uploaded_file.name)
        with open(path, "wb") as f:
            f.write(uploaded_file.read())
        st.success(f" Uploaded {uploaded_file.name}")
        chunks = load_and_split_pdf(path)
        embed_chunks(chunks)

# Step 2: Ask your research question
st.markdown("---")
question = st.text_input(" Ask a question about the paper(s):")
if st.button("Get Answer"):
    if question.strip() == "":
        st.warning("Please enter a question first.")
    else:
        answer = run_qa(question)
        st.markdown("###  Answer:")
        st.write(answer)
