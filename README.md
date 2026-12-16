# 📄 Enterprise Document Q&A Chatbot

### 🤖 AI-Powered Retrieval-Augmented Generation (RAG) Application

<p align="center">
  <a href="https://rag-doc-app-tljpvin6m6tjdnx2x9vwsr.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Click_Here-success?style=for-the-badge" alt="Live Demo"/>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge&logo=meta&logoColor=white"/>
  <img src="https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white"/>
</p>

---

## 🌟 Project Overview

**Enterprise Document Q&A Chatbot** is an AI-powered application built using **Retrieval-Augmented Generation (RAG)**.

It allows users to upload documents and ask questions in natural language. The system retrieves relevant information from uploaded documents using semantic search and generates context-aware answers using an AI language model.

The application helps users quickly understand and retrieve information from large documents without manually searching through every page.

## 🚀 Live Application

🔗 **Try the application here:**

[Enterprise Document Q&A Chatbot – Live Demo](https://rag-doc-app-tljpvin6m6tjdnx2x9vwsr.streamlit.app/)

## ✨ Key Features

- 📤 **Document Upload:** Upload supported documents for processing.
- 🧠 **AI-Powered Question Answering:** Ask questions and receive intelligent responses.
- 🔍 **Semantic Search:** Retrieve relevant document content based on the meaning of questions.
- 📚 **Document Processing:** Extract and process document text for information retrieval.
- ⚡ **Fast Retrieval:** Use FAISS for efficient similarity-based search.
- 💬 **Interactive Chatbot:** Communicate with documents through a conversational interface.
- 🤖 **LLM Integration:** Generate natural-language responses using Google Gemini.
- 🔗 **RAG Pipeline:** Combine document retrieval with AI-generated responses.
- 🌐 **Cloud Deployment:** Access the application online using Streamlit Community Cloud.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| RAG Framework | LangChain |
| Embedding Models | Hugging Face |
| Vector Database | FAISS |
| Large Language Model | Google Gemini |
| Deployment | Streamlit Community Cloud |
| Development Tools | VS Code, Git, GitHub |

## 🔄 How It Works – RAG Architecture

1. **Document Upload:** User uploads a document through the application.
2. **Text Extraction:** Extract text from the uploaded document.
3. **Text Chunking:** Split the extracted content into smaller chunks.
4. **Embedding Generation:** Convert text chunks into vector embeddings.
5. **Vector Storage:** Store embeddings in the FAISS vector database.
6. **Semantic Retrieval:** Retrieve relevant document chunks based on the user's question.
7. **AI Response Generation:** Pass the retrieved context and question to Google Gemini.
8. **Final Answer:** Display the generated response through the Streamlit interface.

## 📁 Project Structure

```text
rag-doc-qa/
│
├── app.py              # Streamlit frontend and chatbot interface
├── rag_pipeline.py     # RAG pipeline and document processing
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🧰 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/dhanvanth022/rag-doc-qa.git
```

### 2. Navigate to the Project Folder

```bash
cd rag-doc-qa
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Credentials

Configure your Google Gemini API key using Streamlit secrets.

Create a file named `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_gemini_api_key_here"
```

For Streamlit Community Cloud, add the same secret under your application's Settings → Secrets.

**Note:** Use the exact environment variable name expected by your application code. Never upload API keys or secret files to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

## 🎯 Project Objectives

- Simplify information retrieval from large documents.
- Reduce manual document searching.
- Demonstrate practical implementation of Generative AI and RAG.
- Integrate semantic search with vector databases.
- Build an interactive AI-powered document assistant.

## 🔮 Future Enhancements

- Support for additional document formats such as PDF, DOCX and CSV.
- Improved document citations and source references.
- Multi-document conversational search.
- User authentication and document management.
- Enhanced retrieval accuracy using reranking techniques.

## 👨‍💻 Author

**Dhanvanth Adari**

🎓 B.Tech – Computer Science and Engineering

**Technical Interests:** Full Stack Development | Generative AI | Data Structures & Algorithms | AI/ML

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>
