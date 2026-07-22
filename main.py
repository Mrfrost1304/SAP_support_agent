from langchain_core.messages import HumanMessage
from graph import graph


config = {
    "configurable": {
        "thread_id": "chat1"
    }
}

print("=" * 60)
print("SAP Support Assistant")
print("Type 'exit' to quit.")
print("=" * 60)

while True:

    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=query)
            ]
        },
        config=config
    )

    print("\nBot:")
    print(result["final_response"])