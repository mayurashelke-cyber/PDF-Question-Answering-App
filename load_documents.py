from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

def get_vectore_db(file_name ="Android-Lollipop-Quick-Start-Guide.pdf"):
    pdf_reader = PdfReader(file_name)
    text = ""
    for p in pdf_reader.pages:
        text = text+' '+p.extract_text()
        
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks=text_splitter.split_text(text)
    client=chromadb.Client()
    collection=client.get_or_create_collection(name="android_vdb")
    collection.add(
        ids=[f"id_{i}" for i in range(len(chunks))],
        documents=chunks
        )    
    return collection

    
