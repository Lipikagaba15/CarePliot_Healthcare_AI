import re

from sql_agent.sql_agent import SQLAgent
from rag.rag_agent import RAGAgent


class QueryRouter:

    def __init__(self):

        print("Initializing SQL Agent...")
        self.sql_agent = SQLAgent()

        print("Initializing RAG Agent...")
        self.rag_agent = RAGAgent()

        self.sql_keywords = [
            "patient",
            "patients",
            "age",
            "gender",
            "blood",
            "doctor",
            "hospitalized",
            "medical condition",
            "admission",
            "billing",
            "bill",
            "insurance cost",
            "room number",
            "count",
            "average",
            "maximum",
            "minimum",
            "highest",
            "lowest",
            "show",
            "list",
            "find",
            "how many",
            "total"
        ]

    def classify(self, question):

        question = question.lower()

        for keyword in self.sql_keywords:

            if keyword in question:
                return "SQL"

        return "RAG"

    def ask(self, question):

        route = self.classify(question)

        print(f"\nRouting → {route}")

        if route == "SQL":

            result = self.sql_agent.answer(question)

            return {
                "agent": "SQL Agent",
                "answer": result["answer"],
                "sql": result.get("sql", "")
            }

        else:

            result = self.rag_agent.answer(question)

            return {
                "agent": "RAG Agent",
                "answer": result["answer"],
                "sources": result["sources"]
            }


if __name__ == "__main__":

    router = QueryRouter()

    while True:

        question = input("\nAsk: ")

        if question.lower() == "exit":
            break

        response = router.ask(question)

        print("\n========================")
        print(response["agent"])
        print("========================\n")

        print(response["answer"])

        if "sql" in response:
            print("\nGenerated SQL:\n")
            print(response["sql"])

        if "sources" in response:

            print("\nSources:\n")

            for source in response["sources"]:

                print(
                    f"{source['file']} | Page {source['page']}"
                )