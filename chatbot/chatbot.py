from chatbot.pdf_loader import generate_pdf_id, load_and_split_pdf
from chatbot.vectorstore import create_vectorstore
from chatbot.rag_chain import build_rag_chain


class PDFChatbot:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.pdf_id = generate_pdf_id(pdf_path)

        self.vectorstore = None
        self.retriever = None
        self.rag_chain = None

    def format_docs(self, docs):
        formatted = []
        for i, doc in enumerate(docs, 1):
            page = doc.metadata.get("page", "Unknown")
            source = doc.metadata.get("source_file", "Unknown")
            formatted.append(
                f"[Source {i} | Page {page} | File: {source}]\n"
                f"{doc.page_content.strip()}"
            )
        return "\n\n".join(formatted)

    def initialize(self):
        chunks = load_and_split_pdf(self.pdf_path, self.pdf_id)
        self.vectorstore, self.retriever = create_vectorstore(chunks, self.pdf_id)
        self.rag_chain = build_rag_chain(self.retriever, self.format_docs)

    def ask(self, question: str):
        return self.rag_chain.invoke(question)

    def test_retrieval(self, query: str):
        docs = self.retriever.invoke(query)
        for i, doc in enumerate(docs, 1):
            print(f"\n[Chunk {i}]")
            print(doc.page_content[:200])
