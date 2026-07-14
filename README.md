# 🤖 IT Help Desk RAG Assistant

A Retrieval-Augmented Generation (RAG) application that answers IT Help Desk questions using a company knowledge base stored as PDF documents.

The project uses a local Large Language Model (LLM) through Ollama and ChromaDB as the vector database.

---

# Features

- Local LLM (Qwen 2.5)
- Local Embedding Model (Nomic Embed Text)
- Chroma Vector Database
- Semantic Search
- PDF Knowledge Base
- Retrieval-Augmented Generation (RAG)
- Source Citation
- Modular Python Architecture

---

# Architecture

```
                    User Question
                          │
                          ▼
                 Embedding Model
               (nomic-embed-text)
                          │
                          ▼
                  ChromaDB Retriever
                          │
               Top-K Relevant Chunks
                          │
                          ▼
                 Prompt Construction
                          │
                          ▼
                 Qwen2.5:1.5B (LLM)
                          │
                          ▼
                   Final Answer
```

---

# Project Structure

```
IT_HelpDesk_RAG/
│
├── data/
│
├── chroma_db/
│
├── src/
│   ├── app.py
│   ├── build_vector_db.py
│   ├── chunker.py
│   ├── config.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── loader.py
│   ├── logger.py
│   ├── prompt_builder.py
│   ├── retriever.py
│   └── vector_store.py
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# Technologies

- Python
- LangChain
- Ollama
- ChromaDB
- Qwen2.5
- Nomic Embed Text
- PyPDF
- RecursiveCharacterTextSplitter

---

# Installation

Clone the repository

```bash
git clone <your repository>
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Download models

```bash
ollama pull qwen2.5:1.5b

ollama pull nomic-embed-text
```

Build Vector Database

```bash
python src/build_vector_db.py
```

Run the chatbot

```bash
python src/app.py
```

---

# Example

Question

```
How do I reset my Windows password?
```

Answer

```
Press Ctrl+Alt+Delete.

Choose Change Password.

If forgotten, use the Self-Service Portal or contact IT.

Password must contain at least 12 characters.
```

Sources

```
KB001_Windows_Password_Reset.pdf

KB012_IT_FAQ.pdf
```

---

# Future Improvements

- Streamlit UI
- Conversation Memory
- Hybrid Search
- Reranking
- Multi-user Authentication
- Docker Deployment
- Cloud Deployment

---

# Author

Ali Fekry Mohamed

Electronics and Communications Engineer

AI / Machine Learning Engineer

Egypt