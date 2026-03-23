'''
IMPORTS ORGANIZED BY PIPELINE FLOW

1. What Was Needed Next
   - Define all external tools required to build the RAG pipeline.
   - Import them in the same order the system will execute.

2. What We Did
   - Imported modules in logical execution order:
     Loader → Splitter → Embeddings → Vector Store → LLM → Prompt → Chains.

3. Why & How It Works
   - Keeping imports aligned with pipeline flow improves readability and mental clarity.
   - Each import represents one stage in the RAG system:
       • PyPDFLoader → Reads PDF
       • RecursiveCharacterTextSplitter → Breaks into chunks
       • OllamaEmbeddings → Converts text to vectors
       • Chroma → Stores vectors
       • OllamaLLM → Generates answers
       • ChatPromptTemplate → Structures input to LLM
       • create_stuff_documents_chain → Injects context into prompt
       • create_retrieval_chain → Connects retriever + LLM
'''

# ====

'''
MODEL CONFIGURATION CONSTANTS

1. What Was Needed Next
   - Define which embedding model and which LLM the system should use.
   - Centralize model names instead of hardcoding inside functions.

2. What We Did
   - Created two constants:
       EMBEDDING_MODEL = "nomic-embed-text"
       LLM_MODEL = "llama3.2:1b"

3. Why & How It Works
   - Keeping model names as constants makes the system configurable and clean.
   - If we want to change models later, we update them in one place.
   - EMBEDDING_MODEL is used by OllamaEmbeddings.
   - LLM_MODEL is used by OllamaLLM.
   - This separates configuration from logic, which is best practice.
'''

# ====

'''
CREATE VECTOR STORE

1. What Was Needed Next
   - After defining models and imports, we needed to convert a PDF
     into a searchable structure for semantic retrieval.

2. What We Did
   - Loaded the PDF into Document objects.
   - Split the text into manageable overlapping chunks.
   - Converted chunks into embedding vectors.
   - Stored them inside Chroma.
   - Returned the vector store for later retrieval.

3. Why & How It Works
   - The loader reads the PDF and extracts text page by page.
   - The splitter ensures chunks are small enough for LLM context limits,
     while overlap preserves meaning across boundaries.
   - The embedding model converts text into numeric vectors.
   - Chroma stores those vectors and builds an index for fast similarity search.
   - Returning the vector store allows us to later retrieve relevant chunks
     when a user asks a question.
'''

# ====

'''
CREATE RAG CHAIN

1. What Was Needed Next
   - After building the vector store, we needed a mechanism to:
     retrieve relevant chunks and generate grounded answers.
   - This connects retrieval + LLM into one callable pipeline.

2. What We Did
   - Initialized the LLM using Ollama.
   - Created a structured prompt with a {context} placeholder.
   - Converted the vector store into a retriever.
   - Built a document chain to inject retrieved chunks into the prompt.
   - Combined retriever + document chain into a single RAG chain.

3. Why & How It Works
   - The retriever finds semantically similar chunks using embeddings.
   - create_stuff_documents_chain inserts those chunks into the prompt.
   - The LLM receives structured context + user question.
   - create_retrieval_chain automates the flow:
       Query → Retrieve → Inject Context → Generate Answer.
   - The returned rag_chain can now be invoked with:
       rag_chain.invoke({"input": question})
'''