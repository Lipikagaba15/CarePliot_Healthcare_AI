import os
import sys
import ollama

# -------------------------------
# Add Project Root to Python Path
# -------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

# -------------------------------
# Imports
# -------------------------------

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from config import (
    VECTOR_DB_PATH,
    EMBEDDING_MODEL,
    OLLAMA_MODEL
)

from utils.prompts import RAG_PROMPT


class RAGAgent:

    def __init__(self):

        print("Loading Embedding Model...")

        self.embedding = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

        print("Loading Vector Database...")

        self.vector_db = FAISS.load_local(
            VECTOR_DB_PATH,
            self.embedding,
            allow_dangerous_deserialization=True
        )

        print("RAG Agent Ready!")

    # ----------------------------------

    def retrieve(self, question):

        docs = self.vector_db.similarity_search(
            question,
            k=3
        )

        return docs

    # ----------------------------------

    def answer(self, question):

        docs = self.retrieve(question)

        context = ""

        for doc in docs:

            context += doc.page_content

            context += "\n\n"

        prompt = RAG_PROMPT.format(
            context=context,
            question=question
        )

        response = ollama.chat(

            model=OLLAMA_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        )

        answer = response["message"]["content"]

        sources = []

        for doc in docs:

            file_name = os.path.basename(
                doc.metadata.get("source", "Unknown")
            )

            page = doc.metadata.get(
                "page",
                "N/A"
            )

            sources.append(
                {
                    "file": file_name,
                    "page": page
                }
            )

        return {

            "answer": answer,

            "sources": sources

        }


# ------------------------------------------

if __name__ == "__main__":

    rag = RAGAgent()

    while True:

        question = input("\nAsk: ")

        if question.lower() == "exit":
            break

        result = rag.answer(question)

        print("\nAnswer\n")

        print(result["answer"])

        print("\nSources")

        for src in result["sources"]:

            print(
                f"{src['file']} | Page {src['page']}"
            )