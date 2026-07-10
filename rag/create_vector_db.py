import os

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from config import (
    POLICY_FOLDER,
    VECTOR_DB_PATH,
    EMBEDDING_MODEL
)


class VectorDatabase:

    def __init__(self):

        self.loader = PyPDFDirectoryLoader(
            POLICY_FOLDER
        )

        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

    def create(self):

        print("Loading PDF files...")

        documents = self.loader.load()

        print(f"Loaded {len(documents)} pages.")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(
            documents
        )

        print(f"Created {len(chunks)} chunks.")

        vector_db = FAISS.from_documents(
            chunks,
            self.embeddings
        )

        os.makedirs(
            VECTOR_DB_PATH,
            exist_ok=True
        )

        vector_db.save_local(
            VECTOR_DB_PATH
        )

        print("\nVector Database Created Successfully!")

        print(VECTOR_DB_PATH)


if __name__ == "__main__":

    VectorDatabase().create()