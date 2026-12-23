
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# Load .env from the StudyBuddy project folder
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)


def get_llm(temperature=0.7, max_tokens=300):

    # Read the selected provider
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    # Option 1: Groq
    if provider == "groq":

        if not os.getenv("GROQ_API_KEY"):
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        return ChatGroq(
            model=os.getenv(
                "GROQ_LARGE_MODEL",
                "openai/gpt-oss-120b"
            ),
            temperature=temperature,
            max_tokens=max_tokens
        )

    # Option 2: Ollama
    elif provider == "ollama":

        return ChatOllama(
            model=os.getenv(
                "OLLAMA_MODEL",
                "llama3.2:1b"
            ),
            temperature=temperature,
            num_predict=max_tokens
        )

    # Invalid provider
    else:
        raise ValueError(
            f"Unsupported LLM_PROVIDER: {provider}. "
            "Choose 'groq' or 'ollama'."
        )
