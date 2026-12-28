
from llm import get_llm

try:
    from langchain_classic.chains.summarize import load_summarize_chain
except ImportError:
    from langchain.chains.summarize import load_summarize_chain


def summarise_chain(documents, chain_type="stuff"):
    if not documents:
        return "No documents found to summarize."

    llm = get_llm()

    try:
        from langchain_classic.chains.summarize import load_summarize_chain
    except ImportError:
        from langchain.chains.summarize import load_summarize_chain

    chain = load_summarize_chain(
        llm,
        chain_type=chain_type
    )

    result = chain.invoke({
        "input_documents": documents
    })

    return result["output_text"]