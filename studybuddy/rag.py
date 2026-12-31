

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.kb import get_retriever
from llm import get_llm


# Convert retrieved documents into readable context
def format_docs(docs):
    formatted_docs = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        # Convert zero-based PDF page to normal page number
        if page is not None:
            page = int(page) + 1
        else:
            page = "Unknown"

        formatted_docs.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# Build the RAG chain
def rag_chain():

    retriever = get_retriever(k=4)
    llm = get_llm()

    prompt = ChatPromptTemplate.from_template(
        """
        You are StudyBuddy, a helpful study assistant.

        Answer the question using ONLY the provided context.

        Rules:
        1. Do not use outside knowledge.
        2. If the answer is not present in the context,
           reply exactly: I don't know.
        3. Do not invent facts, sources, or page numbers.
        4. Keep the answer clear and student-friendly.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    chain = (
        {
            "docs": retriever,
            "question": RunnablePassthrough()
        }
        | RunnablePassthrough.assign(
            context=lambda x: format_docs(x["docs"])
        )
        | RunnablePassthrough.assign(
            answer=(
                prompt
                | llm
                | StrOutputParser()
            )
        )
    )

    return chain
