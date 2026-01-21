import os
import hashlib
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def generate_pdf_id(pdf_path: str) -> str:
    return hashlib.md5(pdf_path.encode()).hexdigest()


def load_and_split_pdf(pdf_path: str, pdf_id: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    for chunk in chunks:
        chunk.metadata["pdf_id"] = pdf_id
        chunk.metadata["source_file"] = os.path.basename(pdf_path)

    return chunks
