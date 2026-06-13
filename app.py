import streamlit as st

from src.langchain_rag import ask_finance_bot


st.set_page_config(
    page_title="Finance Knowledge Bot",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Finance Knowledge Bot")

st.sidebar.title("Settings")

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

question = st.chat_input(
    "Ask a finance question..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer, docs = ask_finance_bot(
                question,
                st.session_state.messages
            )

        st.markdown(answer)

        with st.expander("Sources Used"):

            for idx, doc in enumerate(docs, start=1):

                st.markdown(
                    f"### Source {idx}"
                )

                st.write(
                    doc.page_content
                )

                st.divider()

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )