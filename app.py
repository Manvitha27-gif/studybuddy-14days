
import streamlit as st

from studybuddy.rag import rag_chain
from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain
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

if "rag_answer" not in st.session_state:
    st.session_state.rag_answer = None

if "rag_docs" not in st.session_state:
    st.session_state.rag_docs = []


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
# DAY 11 - ASK MY NOTES
# --------------------------------------------------

st.divider()

st.subheader("📚 Ask My Notes")

st.write(
    "Ask questions about your PDF and text notes. "
    "StudyBuddy will search your Chroma database "
    "and generate answers using your notes."
)

with st.form("ask_notes_form"):

    question = st.text_input(
        "Enter your question:",
        placeholder="What is the main topic of my notes?"
    )

    ask_button = st.form_submit_button(
        "Get Answer",
        use_container_width=True
    )

if ask_button:

    if question.strip():

        try:

            with st.spinner("Searching your notes..."):

                chain = rag_chain()

                result = chain.invoke(question)

            st.session_state.rag_answer = result["answer"]
            st.session_state.rag_docs = result["docs"]

        except Exception as e:

            st.error(f"RAG error: {e}")

    else:

        st.warning("Please enter a question.")


# DISPLAY RAG ANSWER

if st.session_state.rag_answer is not None:

    st.subheader("💡 Answer")

    st.write(st.session_state.rag_answer)

    with st.expander("📖 View Sources"):

        if st.session_state.rag_docs:

            for i, doc in enumerate(
                st.session_state.rag_docs,
                start=1
            ):

                source = doc.metadata.get(
                    "source",
                    "Unknown source"
                )

                page = doc.metadata.get("page")

                if page is not None:
                    page = int(page) + 1
                else:
                    page = "Unknown"

                st.markdown(
                    f"**Source {i}:** {source}"
                )

                st.markdown(
                    f"**Page:** {page}"
                )

                st.write(doc.page_content)

                st.divider()

        else:

            st.write("No sources retrieved.")


# --------------------------------------------------
# DAY 06 - CHAT INTERFACE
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
