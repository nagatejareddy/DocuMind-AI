import streamlit as st


def render_status():

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.session_state.vector_db:

            st.success("🟢 ChromaDB Ready")

        else:

            st.warning("🟡 ChromaDB")

    with col2:

        if st.session_state.rag:

            st.success("🟢 RAG Ready")

        else:

            st.warning("🟡 RAG")

    with col3:

        st.info(

            f"🤖 {st.session_state.model}"

        )