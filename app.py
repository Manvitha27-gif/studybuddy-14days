

import streamlit as st

from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

# Import your existing Day 07 functions
from studybuddy.chains import study_chain, make_flashcards
from studybuddy.chat import chat


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.write("Your AI-powered personal study assistant.")


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# --------------------------------------------------
# SIDEBAR - STUDY TOOLS
# --------------------------------------------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter your study topic",
    placeholder="Example: Python Programming"
)


# EXPLAIN BUTTON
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
            st.sidebar.error(f"Explanation error: {e}")

    else:
        st.sidebar.warning("Please enter a topic.")


# FLASHCARDS BUTTON
if st.sidebar.button("Flashcards", use_container_width=True):

    if topic.strip():
        try:
            with st.spinner("Generating flashcards..."):

                result = make_flashcards(topic)

            st.session_state.flashcards = result.flashcards

        except Exception as e:
            st.sidebar.error(f"Flashcard error: {e}")

    else:
        st.sidebar.warning("Please enter a topic.")


# --------------------------------------------------
# DISPLAY EXPLANATION
# --------------------------------------------------

if st.session_state.explanation:

    st.subheader("📖 Explanation")

    st.write(st.session_state.explanation)


# --------------------------------------------------
# DISPLAY FLASHCARDS
# --------------------------------------------------

if st.session_state.flashcards:

    st.subheader("🗂️ Your Flashcards")

    for i, card in enumerate(
        st.session_state.flashcards,
        start=1
    ):

        with st.expander(
            f"Flashcard {i}: {card.question}"
        ):

            st.write("**Answer:**")

            st.write(card.answer)


# --------------------------------------------------
# DAY 08 - SUMMARISE NOTES
# --------------------------------------------------

st.divider()

st.subheader("📄 Summarise My Notes")

st.write(
    "Generate an AI summary from your PDF and text notes."
)

if st.button("Summarise My Notes", use_container_width=True):

    with st.spinner("Reading your documents..."):

        try:

            documents = load_all("data")

            if not documents:

                st.warning(
                    "No PDF or text files found in data/."
                )

            else:

                st.write(
                    f"Loaded {len(documents)} documents."
                )

                summary = summarise_chain(
                    documents,
                    chain_type="stuff"
                )

                st.success("Summary generated successfully!")

                st.markdown(summary)

        except Exception as e:

            st.error(f"Summarisation error: {e}")


# --------------------------------------------------
# CHAT INTERFACE
# --------------------------------------------------

st.divider()

st.subheader("💬 Chat with StudyBuddy")


# DISPLAY PREVIOUS MESSAGES
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# USER INPUT
user_input = st.chat_input(
    "Ask StudyBuddy anything..."
)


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
