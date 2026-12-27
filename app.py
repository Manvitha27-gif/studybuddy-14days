
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.write("Your AI-powered personal study assistant.")

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter your study topic",
    placeholder="Example: Python Programming"
)

if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Preparing explanation..."):
                result = study_chain.invoke({
                    "topic": topic,
                    "level": "college"
                })
            st.session_state.explanation = str(result)
        except Exception as e:
            st.error(f"Explanation error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Generating flashcards..."):
                result = make_flashcards(topic)
            st.session_state.flashcards = result.flashcards
        except Exception as e:
            st.error(f"Flashcard error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")

# Display explanation
if "explanation" in st.session_state:
    st.subheader("📖 Explanation")
    st.write(st.session_state.explanation)

# Display flashcards
if "flashcards" in st.session_state:
    st.subheader("🗂️ Your Flashcards")

    for i, card in enumerate(st.session_state.flashcards, start=1):
        with st.expander(f"Flashcard {i}: {card.question}"):
            st.write("**Answer:**")
            st.write(card.answer)

st.divider()

# Chat interface
st.subheader("💬 Chat with StudyBuddy")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask StudyBuddy anything...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    try:
        with st.spinner("StudyBuddy is thinking..."):
            reply, updated_history = chat(
                st.session_state.history,
                user_input
            )

        st.session_state.history = updated_history

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

        with st.chat_message("assistant"):
            st.write(reply)

    except Exception as e:
        st.error(f"Chat error: {e}")
