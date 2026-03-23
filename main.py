import os
import streamlit as st
from supporting_functions import create_vector_store, create_rag_chain


# Page Configuration
st.set_page_config(page_title="RAG with Ollama & ChromaDB", layout="wide")
st.title("RAG with Ollama & ChromaDB")
st.write("Upload a PDF and ask questions about its content.")


# Sidebar - File Upload
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    process_button = st.button("Process")


# Session State Initialization
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None


# Document Processing
if process_button and uploaded_file:
    with st.spinner("Processing document..."):

        # Create temporary folder
        temp_dir = "temp_docs"
        os.makedirs(temp_dir, exist_ok=True)

        # Save uploaded file locally
        file_path = os.path.join(temp_dir, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Build vector store and RAG chain
        vector_store = create_vector_store(file_path)
        st.session_state.rag_chain = create_rag_chain(vector_store)
    st.success("Document processed successfully.")


# Question Answering
if st.session_state.rag_chain:

    st.header("Ask your question")
    question = st.text_input("Enter your question")
    
    if st.button("Get Answer"):
        if question:
            with st.spinner("Generating answer..."):
                try:
                    response = st.session_state.rag_chain.invoke(
                        {"input": question}
                    )

                    # Display answer
                    st.subheader("Answer")
                    st.write(response["answer"])

                    # Optional: show retrieved context
                    with st.expander("Show Retrieved Context"): # context is the chunks referred
                        st.write("The following context was used to generate the answer:")
                        for doc in response["context"]:
                            st.info(f"**Content:** {doc.page_content}")

                except Exception as e:
                    st.error(f"Error : {e}")
        else:
            st.warning("Please enter a question")
