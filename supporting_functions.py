# 1 Document Loader
from langchain_community.document_loaders import PyPDFLoader

# 2 Text Splitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 3 Embeddings
from langchain_ollama import OllamaEmbeddings

# 4 Vector Store
from langchain_chroma import Chroma

# 5 LLM
# from langchain_community.llms import Ollama
from langchain_ollama import OllamaLLM

# 6 Prompt Template
from langchain_core.prompts import ChatPromptTemplate

# 7 Stuff Documents Chain (LLM + context formatter)
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

# 8 Retrieval Chain (Retriever + Document Chain)
from langchain_classic.chains import create_retrieval_chain


EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2:1b"


def create_vector_store(file_path):
    """
    Load a PDF, split into chunks, embed, and store in Chroma.
    """
    # loader instance
    loader = PyPDFLoader(file_path)

    # loading docs
    docs = loader.load()

    # text splitter instance
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # split documents
    splits = text_splitter.split_documents(docs)

    # embeddings instance
    embedding = OllamaEmbeddings(model=EMBEDDING_MODEL)

    # create vector store from document chunks and embeddings
    vector_store = Chroma.from_documents(
        documents=splits, 
        embedding=embedding
    )

    return vector_store


def create_rag_chain(vector_store):
    """
    Create a Retrieval-Augmented Generation (RAG) chain 
    using the provided vector store.
    """
    # initialize LLM
    llm = OllamaLLM(model=LLM_MODEL)

    # define structured prompt
    prompt = ChatPromptTemplate.from_template("""
    Answer the following question based only on the provided context.
    Your goal is to provide a detailed and comprehensive answer.
    Extract all relevant information from the context to formulate your response.
    Think step by step and structure your answer logically.
    If the context does not contain the answer to the question, state that the information is not available in the provided context.

    <context>
    {context}
    </context>

    Question: {input}
    """)

    # component 1 : retrieve relevant chunks
    retriever = vector_store.as_retriever() # gives chunks

    # component 2 : passing combined chunks to llm
    combined_retrieved_chunks = create_stuff_documents_chain(llm, prompt) # chunks joined and sent to prompt as context from where llm will answer

    # final step (chaining = componet 1 --> component 2)
    rag_chain = create_retrieval_chain(retriever, combined_retrieved_chunks)

    return rag_chain


