# 🤖 IT Help Desk RAG Assistant

A Retrieval-Augmented Generation (RAG) based IT Help Desk Assistant that combines document retrieval, semantic search, a locally hosted LLM, speech-to-text, text-to-speech, FastAPI, WebSockets, and a browser-based voice interface.

---

## 📌 Project Overview

The system is designed to answer IT support questions using a collection of IT knowledge base documents stored as PDF files.

Instead of relying only on the LLM's pre-trained knowledge, the system retrieves relevant information from the knowledge base and provides it to the LLM as context before generating the final response.

This helps ground the generated answers in the available documentation and reduce hallucinations.

The project supports both:

- Text-based questions
- Voice-based questions

The voice interface allows the user to ask a question through a microphone and receive both streamed speech and progressively displayed text in the browser.

---

## 🏗️ System Architecture

### Full Pipeline

The project contains two main communication paths:

```text
                         IT Help Desk Assistant
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
                 REST API                   WebSocket
                  /ask                      /ws/voice
                    │                           │
              Text Question              ┌──────┴──────┐
                                         │             │
                                    Text Input    Voice Input
                                                       │
                                                 Audio Bytes
                                                       │
                                              Faster-Whisper
                                                       │
                                                       ▼
                                                Question Text
                                                       │
                    ┌──────────────────────────────────┘
                    │
                    ▼
              RAG Retrieval
                    │
                    ▼
               ChromaDB
                    │
                    ▼
             Relevant Chunks
                    │
                    ▼
             Prompt Construction
                    │
                    ▼
             Qwen 2.5 1.5B
                    │
                    ▼
             Generated Response
                    │
              ┌─────┴─────┐
              │           │
          Text Buffer   Piper TTS
              │           │
              │       PCM Audio
              │           │
              └─────┬─────┘
                    │
                    ▼
              Browser Frontend
                    │
             ┌──────┴──────┐
             │             │
        Real-Time Text   Voice Audio

```

---

### Text / REST Pipeline

```text
User Question
     │
     ▼
FastAPI REST API
     │
     ▼
Embedding Model
(nomic-embed-text)
     │
     ▼
ChromaDB
     │
     ▼
Top-K Relevant Chunks
     │
     ▼
Prompt Construction
     │
     ▼
Qwen 2.5 1.5B
(Ollama)
     │
     ▼
Generated Answer
     │
     ▼
JSON Response
```

### Voice / WebSocket Pipeline

```text
Microphone
     │
     ▼
Browser MediaRecorder
     │
     ▼
WebSocket
     │
     ▼
FastAPI Backend
     │
     ▼
Faster-Whisper
     │
     ▼
Question Text
     │
     ▼
RAG Retrieval
     │
     ▼
Qwen 2.5 1.5B
     │
     ▼
Complete Sentence
     │
     ▼
Piper TTS
     │
     ▼
PCM Audio Chunks
     │
     ▼
WebSocket
     │
     ▼
Browser Audio Playback
```

### Full Pipeline

The project contains two main communication paths:

```text
                         IT Help Desk Assistant
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
                 REST API                   WebSocket
                  /ask                      /ws/voice
                    │                           │
              Text Question              ┌──────┴──────┐
                                         │             │
                                    Text Input    Voice Input
                                                       │
                                                 Audio Bytes
                                                       │
                                              Faster-Whisper
                                                       │
                                                       ▼
                                                Question Text
                                                       │
                    ┌──────────────────────────────────┘
                    │
                    ▼
              RAG Retrieval
                    │
                    ▼
               ChromaDB
                    │
                    ▼
             Relevant Chunks
                    │
                    ▼
             Prompt Construction
                    │
                    ▼
             Qwen 2.5 1.5B
                    │
                    ▼
             Generated Response
                    │
              ┌─────┴─────┐
              │           │
          Text Buffer   Piper TTS
              │           │
              │       PCM Audio
              │           │
              └─────┬─────┘
                    │
                    ▼
              Browser Frontend
                    │
             ┌──────┴──────┐
             │             │
        Real-Time Text   Voice Audio

```

---

# 🔄 RAG Pipeline

The RAG pipeline consists of the following stages.

## 1. Document Loading

The system loads IT knowledge base documents stored as PDF files.

Example knowledge base topics include:

- Windows Password Reset
- VPN Setup and Troubleshooting
- Printer Troubleshooting
- WiFi and Network Issues
- Microsoft Outlook Guide
- Microsoft Teams Guide
- New Employee Laptop Setup
- Software Installation Policy
- Email Security and Phishing
- BitLocker Recovery Guide
- IT Policies
- IT FAQ

The PDF documents are loaded and converted into LangChain document objects.

---

## 2. Document Chunking

Large documents are divided into smaller chunks using:

`RecursiveCharacterTextSplitter`

The chunk size and overlap are controlled through the project's configuration.

Chunking allows the retrieval system to search smaller sections of documents instead of entire documents.

---

## 3. Text Embeddings

Each document chunk is converted into a numerical vector representation using:

`nomic-embed-text`

The same embedding model is used to convert user questions into vector representations during retrieval.

This allows the system to perform semantic similarity search.

---

## 4. Vector Database

The generated embeddings are stored in:

`ChromaDB`

ChromaDB is used to store and search the vector representations of the knowledge base chunks.

When a user asks a question, the question is converted into an embedding and compared against the stored document embeddings.

---

## 5. Top-K Retrieval

The retriever returns the most relevant document chunks based on semantic similarity.

The number of retrieved chunks is controlled through:

`TOP_K`

The retrieved chunks are then provided to the LLM as context.

---

## 6. Prompt Construction

The retrieved document chunks are combined into a context.

The final prompt contains:

- Retrieved context
- User question
- Instructions for the LLM

The prompt instructs the model to answer using the provided knowledge base information and avoid making up information.

---

## 7. Local LLM Generation

The project uses:

`Qwen 2.5 1.5B`

The model is hosted locally using:

`Ollama`

The LLM receives the user's question together with the retrieved context and generates the final answer.

---

# 🎤 Voice Pipeline

The project also supports voice-based interaction.

The complete voice flow is:

```text
Microphone
    │
    ▼
Browser MediaRecorder
    │
    ▼
WebSocket
    │
    ▼
FastAPI Backend
    │
    ▼
Faster-Whisper
    │
    ▼
Question Text
    │
    ▼
RAG Pipeline
    │
    ▼
Qwen 2.5 1.5B
    │
    ▼
Generated Answer
    │
    ▼
Sentence Detection
    │
    ▼
Piper TTS
    │
    ▼
PCM Audio Chunks
    │
    ▼
WebSocket
    │
    ▼
Browser
```

## Speech-to-Text (STT)

Voice questions are converted into text using:

**Faster-Whisper**

The current implementation loads the Whisper model locally and uses it to transcribe the recorded audio.

The transcription is then passed into the same RAG pipeline used for normal text questions.

Therefore, both input methods eventually become a common question string before retrieval:

```text
Text Input ───────────────┐
                          │
                          ▼
                     Question Text
                          │
Voice Input → Whisper ────┘
                          │
                          ▼
                     RAG Pipeline
```

---

# 🔊 Text-to-Speech (TTS)

Generated answers can be converted into speech using:

**Piper TTS**

The project uses an English Piper voice model:

`en_US-lessac-medium.onnx`

Piper generates raw PCM audio. The backend divides the generated audio into smaller chunks and streams those chunks through the WebSocket connection.

The browser receives the PCM chunks and plays them using the Web Audio API.

---

# ⚡ Real-Time WebSocket Streaming

The voice interface uses:

**FastAPI WebSockets**

WebSocket endpoint:

```text
/ws/voice
```

The WebSocket supports both:

- Text messages
- Binary audio messages

This allows the same connection to handle text and voice questions.

## Asynchronous LLM + TTS Processing

The backend separates LLM generation and TTS processing using:

- `asyncio`
- `asyncio.Queue`
- Separate LLM and TTS producer tasks

The simplified flow is:

```text
LLM
 │
 ├── Sentence 1 ──► TTS
 │                    │
 │                    ├── Audio Chunk
 │                    │
 │                    └── Sentence Text
 │
 ├── Sentence 2 ──► TTS
 │
 └── Sentence 3 ──► TTS
```

The system does not immediately send every LLM token to the browser.

Instead:

1. The LLM streams tokens.
2. Tokens are accumulated into a text buffer.
3. Complete sentences are detected.
4. A complete sentence is placed into the TTS queue.
5. Piper starts generating speech.
6. The first audio chunk is generated.
7. The first audio chunk is sent to the browser.
8. The corresponding sentence text is then sent.
9. The remaining audio chunks continue streaming.

This design helps keep the text response synchronized with the beginning of its corresponding voice response.

---

# 🌐 Browser Frontend

The project includes a browser-based frontend for interacting with the assistant.

The frontend provides:

- Text input
- Voice recording
- WebSocket communication
- Real-time response text
- Streamed audio playback
- Connection status
- Recording status
- Response completion status

The frontend is implemented using:

- HTML
- CSS
- JavaScript
- WebSocket API
- Web Audio API
- MediaRecorder API

The browser communicates with the backend using:

```text
ws://127.0.0.1:8000/ws/voice
```

## Text Response

The frontend receives sentence text from the backend and progressively displays the response.

## Audio Response

The frontend receives raw PCM audio chunks and converts them into playable audio buffers using the Web Audio API.

The audio is played progressively as chunks arrive.

---

# 🌐 Voice Interface

The browser voice interface is available at:

```text
http://127.0.0.1:8000/voice
```

The interface allows the user to:

1. Enter a text question or record a voice question.
2. Send the question through the WebSocket connection.
3. Transcribe voice input using Faster-Whisper.
4. Retrieve relevant information from ChromaDB.
5. Generate an answer using Qwen.
6. Detect complete sentences.
7. Convert sentences into speech using Piper.
8. Stream audio chunks back to the browser.
9. Display response text progressively.
10. Play the generated voice response in real time.

---

# 🚀 REST API

The RAG pipeline is also exposed through a REST API using:

- FastAPI
- Uvicorn
- Pydantic

## Main Endpoint

```text
POST /ask
```

### Request

```json
{
  "question": "How do I reset my Windows password?"
}
```

### Response

```json
{
  "answer": "..."
}
```

The endpoint retrieves relevant knowledge base chunks, sends the retrieved context together with the question to the local Qwen model, and returns the generated answer as JSON.

---

# 📖 API Documentation

FastAPI automatically provides interactive API documentation through Swagger UI.

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI can be used to:

- View API endpoints
- View request and response schemas
- Test the `/ask` endpoint
- Inspect API responses

---

# 🛠️ Technologies Used

## Programming

- Python

## RAG / AI

- LangChain
- Ollama
- Qwen 2.5 1.5B
- `nomic-embed-text`

## Vector Database

- ChromaDB

## Speech

- Faster-Whisper
- Piper TTS
- English `en_US-lessac-medium` voice model

## Backend

- FastAPI
- Uvicorn
- WebSockets
- Pydantic
- asyncio

## Frontend

- HTML
- CSS
- JavaScript
- WebSocket API
- Web Audio API
- MediaRecorder API

## Document Processing

- PyPDF
- RecursiveCharacterTextSplitter

---

# 📂 Project Structure

```text
IT_HelpDesk_RAG/
│
├── data/
│   └── IT knowledge base PDF files
│
├── src/
│   ├── api.py
│   ├── app.py
│   ├── config.py
│   ├── llm.py
│   └── text_buffer.py
│
├── voice_services/
│   ├── stt.py
│   └── tts.py
│
├── frontend/
│   └── voice.html
│
├── .gitignore
├── README.md
└── requirements.txt
```

> The exact project structure may evolve as the system is further organized.

---

# ⚙️ Configuration

The project uses a centralized configuration file:

```text
src/config.py
```

Important configuration parameters include:

- `CHUNK_SIZE` — Controls the maximum size of each document chunk.
- `CHUNK_OVERLAP` — Defines the amount of overlapping text between consecutive chunks.
- `EMBEDDING_MODEL` — Specifies the Ollama embedding model.
- `CHROMA_PATH` — Defines the location of the ChromaDB vector database.
- `TOP_K` — Controls the number of relevant chunks retrieved.
- `LLM_MODEL` — Specifies the LLM used for answer generation.
- `TEMPERATURE` — Controls the randomness of generated responses.

Centralizing configuration makes it easier to modify system parameters without changing the main application logic.

---

# 📦 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Ali-Fekry/IT_HelpDesk_RAG.git
```

Navigate to the project directory:

```bash
cd IT_HelpDesk_RAG
```

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

## 3. Activate the Virtual Environment

On Windows:

```bash
venv\Scripts\activate
```

After activation, the terminal should display `(venv)`.

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🧠 Ollama Setup

This project uses Ollama to run the LLM and embedding model locally.

Make sure Ollama is installed and running.

## LLM

Pull the Qwen model:

```bash
ollama pull qwen2.5:1.5b
```

## Embedding Model

Pull the embedding model:

```bash
ollama pull nomic-embed-text
```

Verify the installed models:

```bash
ollama list
```

The list should include:

```text
qwen2.5:1.5b
nomic-embed-text
```

---

# 🔊 Piper TTS Model

The project expects the Piper English voice model at:

```text
models/tts/en_US-lessac-medium.onnx
```

The model files are intentionally excluded from Git because model files can be large.

The required Piper model should therefore be downloaded separately and placed in the expected directory.

---

# 🗄️ Building the Vector Database

Place the IT knowledge base PDF files inside:

```text
data/
```

Then run:

```bash
python src/build_vector_db.py
```

The process:

1. Loads the PDF documents.
2. Splits them into chunks.
3. Generates embeddings.
4. Stores the embeddings in ChromaDB.

The generated ChromaDB directory is excluded from Git because it is a generated local artifact.

---

# ▶️ Running the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn src.api:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

---

# 📖 Testing the REST API

Open:

```text
http://127.0.0.1:8000/docs
```

Use:

```text
POST /ask
```

Example request:

```json
{
  "question": "How do I reset my Windows password?"
}
```

The RAG pipeline will:

1. Receive the question through FastAPI.
2. Generate an embedding for the question.
3. Search ChromaDB.
4. Retrieve the Top-K relevant chunks.
5. Build the prompt.
6. Send the prompt to Qwen 2.5 1.5B.
7. Generate the answer.
8. Return the answer as JSON.

---

# 🎤 Testing the Voice Assistant

Open:

```text
http://127.0.0.1:8000/voice
```

Then:

1. Click **Start Recording**.
2. Ask an IT support question.
3. Click **Stop Recording**.
4. The browser sends the recorded audio through WebSocket.
5. Faster-Whisper transcribes the question.
6. The RAG pipeline retrieves relevant information.
7. Qwen generates the answer.
8. Piper converts the generated sentences into speech.
9. Audio chunks are streamed back to the browser.
10. Response text is displayed progressively.
11. The browser plays the streamed audio.

---

# 💡 Example Questions

The assistant can answer questions related to the available IT knowledge base, such as:

- How do I reset my Windows password?
- How can I configure the company VPN?
- What should I do if my printer is not working?
- How do I troubleshoot WiFi and network issues?
- How can I recover my BitLocker key?
- How do I configure Microsoft Outlook?
- How do I use Microsoft Teams?
- How do I report a phishing email?
- How do I set up a new employee laptop?
- What are the IT policies?

The quality of the responses depends on the information available in the knowledge base.

---

# 🔒 Local AI Processing

The core AI components run locally using:

- Ollama
- Faster-Whisper
- Piper

The RAG pipeline therefore does not require sending the knowledge base to a cloud-based LLM API.

This architecture provides greater control over the processing environment and demonstrates how locally hosted AI components can be combined into an end-to-end assistant.

---

# 🎯 Project Objectives

The project aims to demonstrate how modern AI technologies can be combined to create a practical IT support assistant.

Key objectives include:

- Build a practical RAG system.
- Process IT knowledge base documents.
- Generate semantic embeddings.
- Perform vector similarity search.
- Retrieve relevant knowledge before answer generation.
- Use a locally hosted LLM.
- Reduce hallucinations through context grounding.
- Expose the system through FastAPI.
- Implement WebSocket communication.
- Support text and voice interaction.
- Implement local speech-to-text.
- Implement local text-to-speech.
- Stream audio and text responses to a browser.
- Maintain a modular and configurable architecture.

---

# 🔮 Future Improvements

Possible future improvements include:

- Conversation history and multi-turn conversations.
- User authentication and authorization.
- Document upload and automatic indexing.
- Metadata filtering.
- Hybrid search.
- Retrieval reranking.
- Automated retrieval and answer evaluation.
- Unit and integration testing.
- Docker containerization.
- Production deployment.
- Monitoring and observability.

---

# 👨‍💻 Author

**Ali Fekry Mohamed**

Electronics and Communications Engineering Student

Developed as part of my internship at **GB Corp — Digital Transformation AI Department**.

GitHub:

https://github.com/Ali-Fekry/IT_HelpDesk_RAG_Voice_Assistance
