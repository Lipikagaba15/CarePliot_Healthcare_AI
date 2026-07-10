from sql_agent.sql_agent import SQLAgent

agent = SQLAgent()

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    response = agent.answer(question)

    print("\nAnswer:\n")

    print(response["answer"])