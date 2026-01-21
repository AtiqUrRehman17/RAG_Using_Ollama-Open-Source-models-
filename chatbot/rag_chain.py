from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


def build_rag_chain(retriever, format_docs_fn):
    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )

    template = """
You are a helpful assistant that answers questions strictly based on the provided PDF context.

Context:
{context}

Question:
{question}

Rules:
- Use ONLY the given context
- If the answer is not in the context, say:
  "I don't have enough information in this document to answer this question."
- Quote the document when relevant

Answer:
""".strip()

    prompt = ChatPromptTemplate.from_template(template)

    return (
        {
            "context": lambda q: format_docs_fn(retriever.invoke(q)),
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
