# 🚀 DocuMind AI

> **Enterprise Retrieval-Augmented Generation (RAG) Chatbot for Intelligent Document Understanding**

DocuMind AI is an AI-powered document assistant that enables users to upload documents and interact with them using natural language. It leverages **Retrieval-Augmented Generation (RAG)**, **LangChain**, **ChromaDB**, **Hugging Face Embeddings**, and **local Large Language Models (LLMs)** running through **Ollama** to deliver accurate, context-aware responses.

---

## 📌 Features

* 📄 Upload PDF, DOCX, TXT, and Markdown documents
* 💬 Chat with your documents using natural language
* ✂️ Intelligent document chunking
* 🧠 Semantic embeddings using Hugging Face
* 🗄️ ChromaDB Vector Database
* 🔍 Semantic search and document retrieval
* 🤖 Local LLM support via Ollama
* 📊 Interactive Streamlit Dashboard
* 🔒 Fully local processing (No API required)
* ⚡ Fast Retrieval-Augmented Generation (RAG)

---

# 🏗️ System Architecture

```text
                ┌─────────────────────┐
                │ Upload Documents    │
                │ PDF • DOCX • TXT    │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Text Extraction     │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Text Chunking       │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Embedding Model      │
                │ Hugging Face         │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ ChromaDB Vector DB  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ User Question        │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Similarity Search    │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Build Prompt         │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ Ollama LLM           │
                │ Llama3.1 / Mistral   │
                │ Gemma3               │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │ AI Response          │
                └─────────────────────┘
```

---

# ⚙️ Workflow

1. Upload one or more documents.
2. Extract text from the uploaded files.
3. Split the extracted text into overlapping chunks.
4. Generate vector embeddings for each chunk.
5. Store embeddings in ChromaDB.
6. Convert the user's question into an embedding.
7. Retrieve the most relevant document chunks.
8. Build a context-aware prompt.
9. Generate an answer using a local LLM.
10. Display the response.

---

# 🛠️ Tech Stack

| Category             | Technology                         |
| -------------------- | ---------------------------------- |
| Programming Language | Python                             |
| UI                   | Streamlit                          |
| AI Framework         | LangChain                          |
| Vector Database      | ChromaDB                           |
| Embeddings           | Hugging Face Sentence Transformers |
| Local LLM            | Ollama                             |
| Models               | Llama 3.1, Mistral, Gemma 3        |
| PDF Processing       | PyPDF                              |
| DOCX Processing      | python-docx                        |

---

# 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── requirements.txt
├── assets/
│   ├── logo.png
│   └── style.css
│
├── document_loader/
├── text_splitter/
├── embeddings/
├── vectorstore/
├── llm/
├── prompts/
├── rag/
├── uploads/
├── chroma_db/
└── utils/
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/DocuMind-AI.git

cd DocuMind-AI
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download Ollama from:

https://ollama.com

---

# Pull Local Models

```bash
ollama pull llama3.1

ollama pull mistral

ollama pull gemma3:4b
```

---

# Run Ollama

```bash
ollama serve
```

---

# Launch Application

```bash
streamlit run app.py
```

---

# Example Usage

1. Upload a PDF.
2. Click **Process Documents**.
3. Ask questions like:

```text
What is Artificial Intelligence?

Summarize Chapter 2.

Explain Machine Learning.

What are the applications of AI?

Compare AI and Deep Learning.
```

---

# Current Features

* Document Upload
* Text Extraction
* Recursive Chunking
* Hugging Face Embeddings
* ChromaDB Storage
* Semantic Retrieval
* RAG Pipeline
* Ollama Integration
* Streamlit Dashboard
* Interactive Chat Interface

---

# Planned Features

* Source Citations
* Multi-document Search
* Conversation Memory
* Streaming Responses
* OCR Support
* Voice Input & Output
* AI Summarization
* Flashcards & Quiz Generator
* Authentication
* Docker Deployment
* Cloud Deployment

---

# Learning Outcomes

This project helped me gain hands-on experience with:

* Retrieval-Augmented Generation (RAG)
* Large Language Models (LLMs)
* LangChain
* Semantic Search
* Vector Databases
* Embedding Models
* Prompt Engineering
* Streamlit Application Development
* End-to-End AI System Design

---

# Screenshots

Add screenshots of your application here.

```text
assets/

dashboard.png

chat.png

upload.png
```

---

# Future Improvements

* Better UI/UX
* Faster Retrieval
* Hybrid Search
* Multi-modal RAG
* Agentic AI Workflows
* Enterprise Authentication

---

# Author

**Naga Teja Reddy**

AI & Machine Learning Engineer

Passionate about Artificial Intelligence, Computer Vision, Robotics, Autonomous Systems, and Aerospace Technologies.

---

# License

This project is licensed under the **MIT License**.

---

⭐ If you found this project helpful, consider giving it a **Star** on GitHub!
