from pathlib import Path # to navigate to the parent folder

from fastapi import FastAPI, WebSocket # containing the fastapi and websocket functions to use

from fastapi.responses import FileResponse # to create the api response

from pydantic import BaseModel  # to validate the user question

# IMPORT RAG COMPONENTS
from RAG.retriever import get_retriever
from src.llm import get_llm
from RAG.prompt_builder import PROMPT_TEMPLATE

# IMPORT WEBSOCKET SERVICE
from services.websocket_service import handle_voice_websocket

# CREATE FASTAPI APPLICATION INSTANCE
app = FastAPI()

# INITIALIZE RAG COMPONENTS
retriever = get_retriever()
llm = get_llm()

# create the user request model
class QuestionRequest(BaseModel):
    question: str

# create ROOT ENDPOINT (homepage)
@app.get("/")
def home():
    return {"message": "IT Help Desk RAG API is running!"}

# create endpoint for user to ask and respond with normal text
@app.post("/ask")
def ask_question(request: QuestionRequest):
    question = request.question

    # Retrieve relevant documents
    results = retriever.invoke(question)
    # Build context
    context = "\n\n".join([doc.page_content for doc in results])
    # Build prompt
    prompt = PROMPT_TEMPLATE.format(context=context,question=question,)
    # Generate answer
    response = llm.invoke(prompt)
    # Return response
    return {"answer": response.content}

# This endpoint only connects FastAPI's WebSocket route to the WebSocket service.
@app.websocket("/ws/voice")
async def voice_websocket(websocket: WebSocket):
    print("WebSocket endpoint /ws/voice was called.")
    try:
        await handle_voice_websocket(websocket)
    except Exception as error:
        print("WebSocket endpoint error:",repr(error))
        # Do not silently hide WebSocket errors
        raise

# CREATE VOICE TEST WEB PAGE
# Opens: http://localhost:8000/voice-test
# The frontend then connects automatically to (ws://localhost:8000/ws/voice)
@app.get("/voice")
async def voice_test_page():
    frontend_path = (Path(__file__).resolve().parent.parent/ "frontend"/ "index.html")
    print("Serving frontend from:",frontend_path)
    # Check that the file actually exists
    if not frontend_path.exists():
        return { "error": "voice_test.html was not found.","expected_path": str(frontend_path)}
    return FileResponse(frontend_path)