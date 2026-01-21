import os
from chatbot.chatbot import PDFChatbot


def main():
    print("=== PDF RAG Chatbot (Ollama + ChromaDB) ===\n")

    pdf_path = input("Enter path to PDF: ").strip()
    if not os.path.exists(pdf_path):
        print("❌ File not found")
        return

    chatbot = PDFChatbot(pdf_path)
    chatbot.initialize()

    print("\nAsk questions about THIS PDF only.")
    print("Commands: test: <query> | exit\n")

    while True:
        q = input("You: ").strip()

        if q.lower() in ["exit", "quit"]:
            break

        if q.startswith("test:"):
            chatbot.test_retrieval(q[5:].strip())
            continue

        if q:
            print("\nAssistant:", chatbot.ask(q), "\n")


if __name__ == "__main__":
    main()
