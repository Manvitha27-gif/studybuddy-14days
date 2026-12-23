from llm import get_llm

print("Starting StudyBuddy LLM test...")

llm = get_llm()

print("Sending question to the selected model...")

response = llm.invoke(
    "Explain Python in three simple sentences."
)

print("\nAI Response:")
print(response.content)

print("\nTest completed successfully!")