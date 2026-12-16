import streamlit as st
from rag_pipeline import answer_question, build_and_save_index, load_index

st.set_page_config(page_title="Enterprise Document Q&A (RAG)", page_icon="📄", layout="centered")

st.markdown(
    """
    <style>
    .stAppDeployButton, #MainMenu, div[data-testid="stToolbar"] {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Enterprise Document Q&A Bot")
st.caption("Ask questions over multi-page PDFs with FAISS retrieval, Hugging Face embeddings, and Gemini.")

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = load_index()

index_ready = st.session_state.vectorstore is not None

with st.expander("1. Upload & Index PDFs", expanded=not index_ready):
    uploaded_files = st.file_uploader("Choose PDF files", type=["pdf"], accept_multiple_files=True)
    top_k = st.slider("Chunks to retrieve (top-k)", min_value=2, max_value=8, value=4)

    if st.button("Build / Update Vector Index", type="primary", disabled=not uploaded_files, use_container_width=True):
        try:
            with st.spinner("Chunking PDFs and building FAISS index..."):
                st.session_state.vectorstore = build_and_save_index(uploaded_files)
            st.success("Index built and saved.")
            st.rerun()
        except ValueError as e:
            st.error(str(e))

if st.session_state.vectorstore is not None:
    st.info("Vector index ready. Ask your question below.")
else:
    st.warning("Upload PDFs above and build an index to start.")

question = st.text_input("2. Ask a question about your documents:")

if st.button("Ask", type="primary", use_container_width=True) and question.strip():
    if st.session_state.vectorstore is None:
        st.error("Please build or load a FAISS index first.")
    else:
        try:
            with st.spinner("Searching documents and generating grounded answer..."):
                answer, sources = answer_question(st.session_state.vectorstore, question, k=top_k)

            st.subheader("Answer")
            st.write(answer)

            st.subheader("Retrieved Sources")
            for i, doc in enumerate(sources, start=1):
                file_name = doc.metadata.get("source_file", "Document")
                page_num = doc.metadata.get("page_number", "?")
                with st.expander(f"Source {i}: {file_name} (Page {page_num})"):
                    st.write(doc.page_content)
        except Exception as e:
            st.error(str(e))
