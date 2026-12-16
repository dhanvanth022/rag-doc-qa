import os
import tempfile
from typing import List, Tuple
from google import genai
from google.genai import errors, types
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
FALLBACK_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
]
INDEX_DIR = "faiss_index"


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def build_and_save_index(uploaded_files, index_dir: str = INDEX_DIR) -> FAISS:
    all_docs: List[Document] = []

    with tempfile.TemporaryDirectory() as tmp_dir:
        for uploaded_file in uploaded_files:
            tmp_path = os.path.join(tmp_dir, uploaded_file.name)
            with open(tmp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            try:
                loader = PyPDFLoader(tmp_path)
                pages = loader.load()
            except Exception as e:
                raise ValueError(
                    f"Could not read '{uploaded_file.name}'. Please upload a valid, non-corrupted PDF."
                ) from e

            for doc in pages:
                doc.metadata["source_file"] = uploaded_file.name
                doc.metadata["page_number"] = doc.metadata.get("page", 0) + 1
            all_docs.extend(pages)

    if not all_docs:
        raise ValueError("No text could be extracted from the uploaded PDF(s).")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(all_docs)

    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(index_dir)
    return vectorstore


def load_index(index_dir: str = INDEX_DIR) -> FAISS | None:
    if not os.path.exists(os.path.join(index_dir, "index.faiss")):
        return None
    embeddings = get_embeddings()
    return FAISS.load_local(index_dir, embeddings, allow_dangerous_deserialization=True)


def answer_question(
    vectorstore: FAISS,
    question: str,
    k: int = 4,
) -> Tuple[str, List[Document]]:
    docs = vectorstore.similarity_search(question, k=k)

    context_blocks = []
    for idx, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source_file", "Document")
        page = doc.metadata.get("page_number", "?")
        context_blocks.append(
            f"[Source {idx} | File: {source} | Page: {page}]\n{doc.page_content}"
        )

    context_text = "\n\n---\n\n".join(context_blocks)

    client = genai.Client()
    prompt = f"""Use ONLY the context below to answer the user's question.
If the answer cannot be found in the context, reply: "I could not find that information in the uploaded documents."
When you use a fact, cite its source like [Source 1, Page X].

Context:
{context_text}

Question:
{question}
"""

    last_error = None
    for model_id in FALLBACK_MODELS:
        try:
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="You are a precise enterprise document assistant. Never guess outside the provided context.",
                ),
            )
            return response.text or "No response generated.", docs
        except errors.ServerError as e:
            last_error = e
            continue

    raise RuntimeError(
        "All Gemini models are temporarily busy (503). Please wait 10–15 seconds and click Ask again."
    ) from last_error
