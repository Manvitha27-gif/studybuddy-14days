
import os
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Three models
models = {
    "Large Groq": ChatGroq(
        model=os.getenv(
            "GROQ_LARGE_MODEL",
            "llama-3.3-70b-versatile"
        ),
        temperature=0
    ),

    "Small Groq": ChatGroq(
        model=os.getenv(
            "GROQ_SMALL_MODEL",
            "llama-3.1-8b-instant"
        ),
        temperature=0
    ),

    "Local Ollama": ChatOllama(
        model=os.getenv(
            "OLLAMA_MODEL",
            "llama3.2:1b"
        ),
        temperature=0
    )
}

prompts = [
    "Explain AI, ML and Deep Learning with simple examples.",

    "Write a Python program to find the largest number "
    "in a list and explain every line.",

    "Explain how a student can use data science "
    "to solve a real-world problem."
]

for prompt_number, prompt in enumerate(prompts, 1):

    print("\n" + "=" * 60)
    print(f"PROMPT {prompt_number}: {prompt}")
    print("=" * 60)

    for model_name, model in models.items():

        print(f"\n--- {model_name} ---")

        try:
            start_time = time.perf_counter()

            response = model.invoke(prompt)

            end_time = time.perf_counter()

            elapsed = end_time - start_time

            print("Time:", round(elapsed, 2), "seconds")
            print("Answer:\n", response.content)

        except Exception as error:
            print("ERROR:", error)
