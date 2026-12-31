

from pathlib import Path
from functools import lru_cache

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# --------------------------------------------------
# CHROMA DATABASE SETTINGS
# --------------------------------------------------

CHROMA_DIR = str(
    Path(__file__).resolve().parent.parent / "chroma_db"
)

COLLECTION_NAME = "studybuddy_knowledge"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# --------------------------------------------------
# SPLIT DOCUMENTS
# --------------------------------------------------

def split_docs(docs):
    """Split loaded documents into smaller chunks."""

    if not docs:
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(docs)

    return chunks


# --------------------------------------------------
# LOAD EMBEDDINGS
# --------------------------------------------------

@lru_cache(maxsize=1)
def get_embeddings():
    """Load the local Hugging Face embedding model once."""

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )


# --------------------------------------------------
# LOAD CHROMA VECTOR STORE
# --------------------------------------------------

def get_vectorstore():
    """Load the persistent Chroma database."""

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR
    )

    return vector_store


# --------------------------------------------------
# BUILD CHROMA INDEX
# --------------------------------------------------

def build_index(docs):
    """Add document chunks to Chroma if the database is empty."""

    if not docs:
        raise ValueError(
            "No documents found. Add PDF or TXT files to the data folder."
        )

    chunks = split_docs(docs)

    if not chunks:
        raise ValueError("Document splitting produced no chunks.")

    vector_store = get_vectorstore()

    existing_ids = vector_store.get()["ids"]

    if existing_ids:
        print(
            f"Chroma already contains {len(existing_ids)} chunks."
        )
        print("Skipping indexing to avoid duplicates.")

    else:
        vector_store.add_documents(chunks)

        print(
            f"Successfully added {len(chunks)} chunks to Chroma."
        )

    return vector_store


# --------------------------------------------------
# GET RETRIEVER
# --------------------------------------------------

def get_retriever(k=4):
    """Return a similarity-search retriever."""

    if k < 1:
        raise ValueError("k must be at least 1.")

    vector_store = get_vectorstore()

    existing_ids = vector_store.get()["ids"]

    if not existing_ids:
        raise ValueError(
            "Chroma database is empty. Run build_index(docs) first."
        )

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k
        }
    )

    return retriever
