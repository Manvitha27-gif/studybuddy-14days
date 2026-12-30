
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
# Your other existing imports
from pathlib import Path
from langchain_chroma import Chroma 
CHROMA_DIR = str(Path(__file__).resolve().parent.parent / "chroma_db")

COLLECTION_NAME = "studybuddy_knowledge"

# Selected chunk size
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100

# Local embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(docs):
    """
    Split documents into smaller chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(docs)

    return chunks


def get_embeddings():
    """
    Load and return the embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    return embeddings


def build_index(docs):
    """
    Build the Chroma index only if it is empty.
    docs should contain the original loaded documents.
    """

    chunks = split_docs(docs)
    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR
    )

    # Check whether documents already exist
    existing_ids = vector_store.get()["ids"]

    if len(existing_ids) == 0:
        vector_store.add_documents(chunks)
        print(f"Added {len(chunks)} chunks to Chroma.")
    else:
        print(f"Chroma already contains {len(existing_ids)} chunks.")
        print("Skipping indexing to avoid duplicates.")

    return vector_store


def get_retriever(search_type="similarity", k=4):
    """
    Return a Chroma retriever.
    Supports similarity search and MMR.
    """

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR
    )

    return vector_store.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k": k,
            "fetch_k": max(20, k * 2)
        }
    )