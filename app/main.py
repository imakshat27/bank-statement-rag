import streamlit as st
from rag.retriever import retrieve_relevant_chunks
from parsing.markdown_parser import extract_markdown
from rag.chunker import chunk_markdown_tables
from llm.qwen_client import ask_qwen


st.set_page_config(page_title="Bank Statement RAG")

st.title("Bank Statement Chat")

uploaded_file = st.file_uploader(
    "Upload Bank Statement PDF",
    type="pdf"
)

if uploaded_file:

    save_path = f"data/uploads/{uploaded_file.name}"

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF uploaded successfully!")

    markdown = extract_markdown(save_path)

    chunks = chunk_markdown_tables(markdown)

    st.subheader("Markdown Preview")

    st.text_area(
        "Markdown",
        markdown[:5000],
        height=300
    )

    st.subheader("Ask Questions")

    question = st.text_input(
        "Ask something about the statement"
    )

    if question:

        context = retrieve_relevant_chunks(
            chunks,
            question
        )

        with st.spinner("Thinking..."):

            answer = ask_qwen(
                context,
                question
            )

        st.subheader("Answer")

        st.write(answer)