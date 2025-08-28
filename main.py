from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from agent import build_agent

def main():
    load_dotenv()
    agent_executor = build_agent()

    print("Welcome! I'm your AI Assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("\n> ").strip()

        if user_input.lower() == "quit":
            break

        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream({"messages": [HumanMessage(content=user_input)]}):
            if 'agent' in chunk and 'messages' in chunk['agent']:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()

if __name__ == "__main__":
    main()


