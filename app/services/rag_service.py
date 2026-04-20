# app/services/rag_service.py

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import PyPDFLoader
import os


class RAGService:
    def __init__(self, persist_dir="./chroma_db"):
        self.persist_dir = persist_dir
        self.embedding = OpenAIEmbeddings()

        self.db = Chroma(
            persist_directory=self.persist_dir,
            embedding_function=self.embedding
        )

    # -----------------------
    # 🔹 LOAD REGULATIONS
    # -----------------------
    def load_documents(self, pdf_path):
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(documents)

        self.db.add_documents(chunks)
        self.db.persist()

    # -----------------------
    # 🔹 SEARCH
    # -----------------------
    def search(self, query, k=3):
        results = self.db.similarity_search(query, k=k)

        return "\n\n".join([doc.page_content for doc in results])