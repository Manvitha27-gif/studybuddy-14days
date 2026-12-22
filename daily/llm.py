

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def get_llm(temperature=0, max_tokens=300):

    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("API key not found in .env")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=temperature,
        max_tokens=max_tokens,
        api_key=api_key
    )

    return llm
