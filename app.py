import streamlit as st

from pdf_processor import (
    extract_text_from_pdfs,
    split_documents
)

from vector_store import create_vector_store

from rag_pipeline import (
    answer_question,
    summarize_document
)

from agent import ask_agent


st.set_page_config(
    page_title="Multi-PDF AI Research Assistant",
    page_icon="📚",
    layout="wide"
)


# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = []

if "document_names" not in st.session_state:
    st.session_state.document_names = []

if "messages" not in st.session_state:
    st.session_state.messages = []


# Application heading
st.title("📚 Multi-PDF ChatApp AI Agent")

st.write(
    "Upload multiple PDFs, ask questions, compare documents "
    "and generate summaries using a local AI model."
)


# Sidebar
with st.sidebar:
    st.header("Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process PDFs", use_container_width=True):

        if not uploaded_files:
            st.warning("Please upload at least one PDF.")

        else:
            try:
                with st.spinner("Extracting PDF text..."):
                    documents = extract_text_from_pdfs(uploaded_files)

                if not documents:
                    st.error(
                        "No readable text found. "
                        "The PDFs may be scanned or empty."
                    )

                else:
                    with st.spinner("Splitting documents into chunks..."):
                        chunks = split_documents(documents)

                    with st.spinner("Creating embeddings..."):
                        vector_store = create_vector_store(chunks)

                    st.session_state.vector_store = vector_store

                    st.session_state.document_names = list(
                        dict.fromkeys(
                            file.name for file in uploaded_files
                        )
                    )

                    st.session_state.messages = []

                    st.success(
                        f"Successfully processed "
                        f"{len(uploaded_files)} PDF(s)!"
                    )

                    st.write(f"Pages extracted: {len(documents)}")
                    st.write(f"Chunks created: {len(chunks)}")

            except Exception as error:
                st.error(f"Error processing PDFs: {error}")

    if st.session_state.document_names:
        st.divider()

        st.subheader("Uploaded Documents")

        for name in st.session_state.document_names:
            st.write(f"📄 {name}")

        if st.button("Clear Documents", use_container_width=True):
            st.session_state.vector_store = []
            st.session_state.document_names = []
            st.session_state.messages = []

            st.rerun()


# Main application
if not st.session_state.vector_store:

    st.info("Upload and process PDFs from the sidebar to get started.")

else:

    st.success(
        f"{len(st.session_state.document_names)} PDF(s) ready for questions."
    )

    use_agent = st.checkbox(
        "Enable AI Agent (tool calling)",
        value=False
    )

    # Document summary
    with st.expander("Summarize a document"):

        selected_document = st.selectbox(
            "Choose a PDF",
            st.session_state.document_names
        )

        if st.button("Generate Summary"):

            with st.spinner("Generating summary..."):
                summary, summary_docs = summarize_document(
                    st.session_state.vector_store,
                    selected_document
                )

            st.markdown(summary)

            pages = sorted({
                doc["metadata"]["page"]
                for doc in summary_docs
            })

            st.caption(
                f"Source: {selected_document} | "
                f"Pages included: {len(pages)}"
            )

    st.divider()

    st.subheader("Chat with your PDFs")

    # Display conversation history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant" and message.get("sources"):
                with st.expander("View source references"):

                    for source in message["sources"]:
                        st.write(
                            f"📄 {source['metadata']['source']} "
                            f"— Page {source['metadata']['page']}"
                        )

    # User input
    question = st.chat_input("Ask something about your uploaded PDFs...")

    if question:

        previous_history = st.session_state.messages.copy()

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                with st.spinner("Thinking..."):

                    if use_agent:
                        answer, sources = ask_agent(
                            st.session_state.vector_store,
                            question,
                            st.session_state.document_names,
                            history=previous_history
                        )

                    else:
                        answer, sources = answer_question(
                            st.session_state.vector_store,
                            question,
                            history=previous_history
                        )

                st.markdown(answer)

                if sources:
                    with st.expander("View source references"):

                        for source in sources:
                            st.write(
                                f"📄 {source['metadata']['source']} "
                                f"— Page {source['metadata']['page']}"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                error_message = (
                    f"Something went wrong: {error}. "
                    "Check that Ollama is running and both models are installed."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })