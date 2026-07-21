# Import the FastAPI framework
from fastapi import FastAPI
#FastAPI uses Pydantic to define and validate incoming data
from pydantic import BaseModel

#import the models already built 
from src.retriever import get_retriever
from src.llm import get_llm

#import the promt template implemented before
from src.prompt_builder import PROMPT_TEMPLATE

#Create an instance of the FastAPI application
app = FastAPI()
retriever = get_retriever()
llm = get_llm()

#Create the Request Model
class QuestionRequest(BaseModel):
    question: str

# Define a GET endpoint at the root URL "/"
@app.get("/")
def home():

    # Return a JSON response
    return {
        "message": "IT Help Desk RAG API is running!"
    }

#create the POST /ask endpoint
@app.post("/ask")

#FastAPI receives the JSON from the client and automatically converts it into a Python object
def ask_question(request: QuestionRequest):

    # Get the user's question from the request body
    question = request.question

    # Retrieve the most relevant document chunks
    results = retriever.invoke(question)

    # Build the context from the retrieved chunks
    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    # Build the final prompt
    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question,
    )

    # Send the prompt to the LLM
    response = llm.invoke(prompt)

    # Return the answer as JSON
    return {
        "answer": response.content
    }