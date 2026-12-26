
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from llm import get_llm


# StudyBuddy personality
SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI study assistant.

Your responsibilities:
1. Help students understand difficult topics.
2. Encourage learners positively.
3. Explain concepts in simple language.
4. Give examples whenever helpful.
5. At the end of explanations, ask one
   check-your-understanding question.
6. Remember information from the conversation
   when it is available in the chat history.
"""


# Main chat function
def chat(history, user_text):

    # Add system message when starting a new chat
    if not history:
        history = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

    # Add user's message
    history.append(
        HumanMessage(content=user_text)
    )

    # Get the LLM
    llm = get_llm()

    # Send complete conversation history
    response = llm.invoke(history)

    # Extract AI response
    reply = str(response.content)

    # Add AI response to history
    history.append(
        AIMessage(content=reply)
    )

    return reply, history


# History trimming function
def trim_history(history):

    if not history:
        return []

    # Preserve system message
    system_message = history[0]

    # Keep only the last four conversation messages
    recent_messages = history[1:][-4:]

    return [system_message] + recent_messages


# Terminal chat loop
if __name__ == "__main__":

    history = []

    print("\n===== Welcome to StudyBuddy =====")
    print("Type 'exit' to stop chatting.")
    print("Type '/trim' to keep only the last four messages.")

    while True:

        user_text = input("\nYou: ").strip()

        if user_text.lower() == "exit":
            print("StudyBuddy: Keep learning! Goodbye!")
            break

        if user_text == "/trim":

            history = trim_history(history)

            print("\nHistory trimmed successfully!")
            print("Remaining messages:", len(history) - 1)
            continue

        if not user_text:
            continue

        try:
            reply, history = chat(history, user_text)
            print("\nStudyBuddy:", reply)

        except Exception as e:
            print("Error:", e)
