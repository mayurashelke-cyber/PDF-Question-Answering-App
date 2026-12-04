import streamlit as st
from PyPDF2 import PdfReader
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
import chromadb
import os

load_dotenv()

if "GROQ_API_KEY" in st.secrets:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
uploaded_file = st.file_uploader("Upload PDF File", type=["pdf"])

if uploaded_file is None:
    st.info("Please upload a PDF file.")
    st.stop()

pdf_reader = PdfReader(uploaded_file)

text = ""
for page in pdf_reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_text(text)

client = chromadb.Client()
collection = client.get_or_create_collection(name="android_vdb")

collection.add(
    ids=[f"id_{i}" for i in range(len(chunks))],
    documents=chunks
)

question = st.text_input("Enter your question")

if question:
    search_result = collection.query(
        query_texts=[question],
        n_results=3
    )

    llm = ChatGroq(model="llama-3.3-70b-versatile")

    prompt = f""" i will provide you question and the documents and the list of documentscontaining answer of given question
you have to understand question and compose or create answer of given of question from given documnents.
    Question: {question}
    Context: {search_result['documents'][0]}
    """
    response = llm.invoke(prompt)
    st.subheader("Answer")
    st.write(response.content)
