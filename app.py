import streamlit as st
from PIL import Image

# -----------------------------
# Document Loader
# -----------------------------
from document_loader.save_files import save_uploaded_file
from document_loader.loader import load_document

# -----------------------------
# Chunking
# -----------------------------
from text_splitter.splitter import DocumentSplitter

# -----------------------------
# Vector Store
# -----------------------------
from vectorstore.chroma_store import ChromaVectorStore

# -----------------------------
# RAG
# -----------------------------
from rag.pipeline import RAGPipeline

# -----------------------------
# Page Configuration
# -----------------------------
logo = Image.open("assets/logo.png")

st.set_page_config(
    page_title="DocuMind AI",
    page_icon=logo,
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load CSS
# -----------------------------
try:
    with open("assets/style.css") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )
except:
    pass

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "documents" not in st.session_state:
    st.session_state.documents = []

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "rag" not in st.session_state:
    st.session_state.rag = None

# -----------------------------
# Header
# -----------------------------
from PIL import Image

logo = Image.open("assets/logo.png")

col1, col2 = st.columns([1, 8])

with col1:
    st.image(logo, width=120)

with col2:
    st.markdown(
        """
        # DocuMind AI

        **Enterprise RAG Chatbot**
        """
    )

st.divider()

# =====================================================
# Sidebar
# =====================================================

with st.sidebar:

    st.image("assets/logo.png", width=120)

    st.markdown("## DocuMind AI")

    st.caption("Your Documents, Smarter Answers")
    
    st.divider()

    st.header("📂 Documents")

    uploaded_files = st.file_uploader(

        "Upload PDF / DOCX / TXT / Markdown",

        type=[
            "pdf",
            "docx",
            "txt",
            "md"
        ],

        accept_multiple_files=True

    )

    st.divider()

    st.subheader("⚙ Settings")

    llm_provider = st.selectbox(

        "LLM",

        [

            "openai",

            "ollama"

        ]

    )

    chunk_size = st.slider(

        "Chunk Size",

        300,

        2000,

        1000,

        100

    )

    overlap = st.slider(

        "Chunk Overlap",

        0,

        500,

        200,

        50

    )

    st.divider()

    process = st.button(

        "🚀 Process Documents",

        use_container_width=True

    )

# =====================================================
# Process Documents
# =====================================================

if process:

    if not uploaded_files:

        st.warning(

            "Please upload at least one document."

        )

    else:

        documents = []

        with st.spinner(

            "📄 Reading Documents..."

        ):

            for uploaded_file in uploaded_files:

                saved_path = save_uploaded_file(

                    uploaded_file

                )

                docs = load_document(

                    saved_path

                )

                documents.extend(

                    docs

                )

        # ------------------------------------
        # Chunking
        # ------------------------------------

        with st.spinner(

            "✂ Splitting Documents..."

        ):

            splitter = DocumentSplitter(

                chunk_size=chunk_size,

                chunk_overlap=overlap

            )

            chunks = splitter.split_documents(

                documents

            )

        # ------------------------------------
        # ChromaDB
        # ------------------------------------

        with st.spinner(

            "🧠 Creating Embeddings..."

        ):

            vector_db = ChromaVectorStore()

            vector_db.add_documents(

                chunks

            )

        # ------------------------------------
        # RAG
        # ------------------------------------

        rag = RAGPipeline(
            vector_db.get_vector_store()
        )

        st.session_state.documents = documents

        st.session_state.chunks = chunks

        st.session_state.vector_db = vector_db

        st.session_state.rag = rag

        st.success(

            f"""
✅ Successfully processed

Documents : {len(documents)}

Chunks : {len(chunks)}
"""

        )


# =====================================================
# Dashboard
# =====================================================

st.subheader("📊 Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Documents",
    len(st.session_state.documents)
)

col2.metric(
    "Chunks",
    len(st.session_state.chunks)
)

if st.session_state.vector_db is not None:
    col3.metric("Vector DB", "Ready ✅")
else:
    col3.metric("Vector DB", "Waiting")

if st.session_state.rag is not None:
    col4.metric("RAG", "Ready 🚀")
else:
    col4.metric("RAG", "Waiting")

st.divider()

# =====================================================
# Document Preview
# =====================================================

with st.expander("📄 Uploaded Documents", expanded=False):

    if len(st.session_state.documents) == 0:

        st.info("No documents processed.")

    else:

        for i, doc in enumerate(st.session_state.documents):

            st.markdown(f"### Document {i+1}")

            st.json(doc["metadata"])

            preview = doc["text"][:500]

            st.text(preview)

            st.divider()

# =====================================================
# Chunk Preview
# =====================================================

with st.expander("🧩 Generated Chunks", expanded=False):

    if len(st.session_state.chunks) == 0:

        st.info("Chunks will appear here.")

    else:

        st.success(

            f"{len(st.session_state.chunks)} chunks generated."

        )

        for i, chunk in enumerate(st.session_state.chunks):

            st.markdown(f"### Chunk {i+1}")

            st.json(chunk["metadata"])

            st.write(chunk["text"])

            st.divider()

# =====================================================
# Chat Section
# =====================================================

st.subheader("💬 Chat with your Documents")

if len(st.session_state.messages) == 0:

    with st.chat_message("assistant"):

        st.markdown(
            """
👋 Welcome to **DocuMind AI**

Upload documents and ask questions.

Example:

- Summarize this PDF
- Explain Chapter 3
- What is Machine Learning?
- Compare AI and ML
"""
        )

# =====================================================
# Display Chat History
# =====================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =====================================================
# User Input
# =====================================================

question = st.chat_input(

    "Ask anything about your documents..."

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

    if st.session_state.rag is None:

        with st.chat_message("assistant"):

            st.error(

                "Please upload and process documents first."

            )

        st.stop()



# =====================================================
# Assistant Response
# =====================================================

with st.chat_message("assistant"):

    response_placeholder = st.empty()

    full_response = ""

    # -----------------------------
    # RAG Response
    # -----------------------------
    try:

        answer, sources = st.session_state.rag.ask(question)

    except Exception as e:

        answer = f"Error : {e}"

        sources = []

    # -----------------------------
    # Streaming Animation
    # -----------------------------
    import time

    words = answer.split()

    for word in words:

        full_response += word + " "

        response_placeholder.markdown(full_response + "▌")

        time.sleep(0.02)

    response_placeholder.markdown(full_response)

# =====================================================
# Save Chat
# =====================================================

st.session_state.messages.append(

    {

        "role": "assistant",

        "content": full_response

    }

)

# =====================================================
# Sources
# =====================================================

if len(sources) > 0:

    st.markdown("---")

    st.markdown("## 📚 Sources")

    for source in sources:

        filename = source.get("source", "Unknown")

        page = source.get("page", "-")

        chunk = source.get("chunk_id", "-")

        st.info(

            f"""

📄 **{filename}**

Page : {page}

Chunk : {chunk}

"""

        )

# =====================================================
# Conversation Memory
# =====================================================

if "history" not in st.session_state:

    st.session_state.history = []

st.session_state.history.append(

    {

        "question": question,

        "answer": full_response

    }

)

# =====================================================
# Sidebar History
# =====================================================

with st.sidebar:

    st.divider()

    st.subheader("🕒 Recent Questions")

    if len(st.session_state.history) == 0:

        st.caption("No questions yet.")

    else:

        for chat in reversed(

            st.session_state.history[-10:]

        ):

            st.caption(chat["question"])

# =====================================================
# Download Chat
# =====================================================

chat_text = ""

for msg in st.session_state.messages:

    role = msg["role"].upper()

    chat_text += f"{role}\n"

    chat_text += msg["content"]

    chat_text += "\n\n"

st.download_button(

    "📥 Download Chat",

    chat_text,

    file_name="chat_history.txt",

    mime="text/plain",

)

# =====================================================
# Clear Chat
# =====================================================

if st.sidebar.button(

    "🗑 Clear Conversation",

    use_container_width=True

):

    st.session_state.messages = []

    st.session_state.history = []

    st.rerun()

# =====================================================
# Statistics Panel
# =====================================================

st.divider()

st.subheader("📈 Session Statistics")

stat1, stat2, stat3 = st.columns(3)

stat1.metric(
    "Questions Asked",
    len(st.session_state.history)
)

stat2.metric(
    "Uploaded Documents",
    len(st.session_state.documents)
)

stat3.metric(
    "Generated Chunks",
    len(st.session_state.chunks)
)

# =====================================================
# Sidebar Information
# =====================================================

with st.sidebar:

    st.divider()

    st.subheader("ℹ Project Status")

    if st.session_state.vector_db:

        st.success("Vector Database Ready")

    else:

        st.warning("Vector Database Not Created")

    if st.session_state.rag:

        st.success("RAG Pipeline Ready")

    else:

        st.warning("RAG Pipeline Not Ready")

# =====================================================
# Footer
# =====================================================

st.divider()

st.markdown(
    """
<div style="text-align:center;padding:20px">

###  🤖 DocuMind AI

Enterprise RAG Chatbot

Built with ❤️ using

Streamlit • LangChain • ChromaDB • HuggingFace • OpenAI

</div>
""",
    unsafe_allow_html=True,
)

# =====================================================
# Error Handling
# =====================================================

try:

    pass

except Exception as e:

    st.error(f"Application Error: {e}")