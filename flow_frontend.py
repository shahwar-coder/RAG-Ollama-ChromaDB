'''
IMPORTS — STREAMLIT UI ENTRY POINT

1. What Was Needed Next
   - Set up the UI layer and connect it to backend logic.
   - Import tools required for file handling and RAG execution.

2. What We Did
   - Imported os for local file saving.
   - Imported streamlit for building the web UI.
   - Imported backend functions to build vector store and RAG chain.

3. Why & How It Works
   - os helps create folders and save uploaded PDFs locally.
   - streamlit provides interactive components like file upload and buttons.
   - create_vector_store handles document ingestion.
   - create_rag_chain connects retrieval + LLM.
   - This keeps UI and business logic separated, making the system clean and maintainable.
'''

# ====

'''
PAGE CONFIGURATION — STREAMLIT UI

1. What Was Needed Next
   - Define how the app should appear and introduce the user
     to what the system does.

2. What We Did
   - Set page title and layout using set_page_config.
   - Added a main title for the application.
   - Added a short description explaining its purpose.

3. Why & How It Works
   - set_page_config controls browser tab name and layout width.
   - st.title creates the main heading.
   - st.write provides a simple explanation for user clarity.
   - This improves usability and gives immediate context about
     the system’s function.
'''

# ====

'''
SIDEBAR — FILE UPLOAD SECTION

1. What Was Needed Next
   - Provide a way for the user to input a document.
   - Keep file upload controls separate from the main interaction area.

2. What We Did
   - Used st.sidebar to place controls on the side.
   - Added a file uploader restricted to PDF type.
   - Added a "Process" button to trigger ingestion.

3. Why & How It Works
   - st.sidebar organizes UI elements cleanly without cluttering the main view.
   - st.file_uploader allows users to upload a file as an in-memory object.
   - The "Process" button ensures we don’t automatically process on upload.
     It gives controlled execution of the ingestion pipeline.
'''

# ====

'''
SESSION STATE INITIALIZATION

1. What Was Needed Next
   - Ensure that the RAG chain persists across Streamlit reruns.
   - Prevent loss of the chain object when user interacts with UI elements.

2. What We Did
   - Checked if "rag_chain" exists in st.session_state.
   - If not, initialized it to None.

3. Why & How It Works
   - Streamlit reruns the entire script on every interaction.
   - Normal variables reset on each rerun.
   - st.session_state preserves values across reruns.
   - By initializing rag_chain once, we ensure it remains available
     for answering questions after processing the document.
'''