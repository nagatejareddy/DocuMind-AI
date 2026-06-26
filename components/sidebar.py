import streamlit as st


def render_sidebar():
    """
    Professional Sidebar
    Returns:
        uploaded_files
        settings (dict)
        process_clicked
    """

    with st.sidebar:

        st.markdown(
            """
            <h2 style="margin-bottom:0px;">
            📂 Documents
            </h2>
            """,
            unsafe_allow_html=True,
        )

        st.caption("Upload one or more documents")

        uploaded_files = st.file_uploader(
            label="",
            type=["pdf", "docx", "txt", "md"],
            accept_multiple_files=True,
        )

        st.divider()

        # -----------------------------
        # Uploaded Files
        # -----------------------------

        st.subheader("📄 Uploaded Files")

        if uploaded_files:

            for file in uploaded_files:

                col1, col2 = st.columns([4, 1])

                with col1:
                    st.write(f"📄 {file.name}")

                with col2:
                    st.button(
                        "👁",
                        key=f"preview_{file.name}",
                        help="Preview (implement later)"
                    )

        else:

            st.info("No documents uploaded.")

        st.divider()

        # -----------------------------
        # LLM
        # -----------------------------

        st.subheader("🤖 Language Model")

        model = st.selectbox(
            "Choose Model",
            [
                "llama3.1",
                "gemma3:4b",
                "mistral",
            ],
        )

        temperature = st.slider(
            "Temperature",
            0.0,
            1.0,
            0.2,
            0.1,
        )

        top_k = st.slider(
            "Retriever Top K",
            1,
            10,
            5,
        )

        st.divider()

        # -----------------------------
        # Chunk Settings
        # -----------------------------

        st.subheader("✂ Chunk Settings")

        chunk_size = st.slider(
            "Chunk Size",
            200,
            2000,
            1000,
            100,
        )

        overlap = st.slider(
            "Chunk Overlap",
            0,
            500,
            200,
            25,
        )

        st.divider()

        # -----------------------------
        # Status
        # -----------------------------

        st.subheader("📊 Database Status")

        docs = len(st.session_state.get("documents", []))
        chunks = len(st.session_state.get("chunks", []))

        st.metric("Documents", docs)
        st.metric("Chunks", chunks)

        if st.session_state.get("vector_db"):

            st.success("✅ ChromaDB Ready")

        else:

            st.warning("⚠ ChromaDB Not Ready")

        st.divider()

        # -----------------------------
        # Process
        # -----------------------------

        process_clicked = st.button(
            "🚀 Process Documents",
            use_container_width=True,
            type="primary",
        )

        settings = {

            "model": model,

            "temperature": temperature,

            "top_k": top_k,

            "chunk_size": chunk_size,

            "overlap": overlap,

        }

        return uploaded_files, settings, process_clicked