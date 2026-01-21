from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma


def create_vectorstore(chunks, pdf_id: str):
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text:v1.5"
    )

    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )

    vectorstore.add_documents(chunks)
    vectorstore.persist()

    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 5,
            "fetch_k": 10,
            "lambda_mult": 0.7,
            "filter": {"pdf_id": pdf_id}
        }
    )

    return vectorstore, retriever
