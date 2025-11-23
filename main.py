from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Import tool modules (placeholders for actual implementations)
from tools.calculator import calculator_tool
from tools.weather import weather_tool
from tools.search_tool import search_tool
from agent import run_agent

# Import document storage and querying functions
from rag_engine import store_document



# Import LLM client
from llm_client import ask_llm # Import the LLM client function

app = FastAPI()

# Allow frontend (React / anything) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------- Test Route --------
@app.get("/")
def home():
    return {"message": "GenAI Backend Running!"}


# -------- Upload Document Route ------------
@app.post("/upload")
async def upload_doc(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")

    # Store in vector DB
    store_document(text, file.filename)

    return {"status": "Document stored", "filename": file.filename}


# -------- Ask Question Route ------------
"""
Now:
/ask → calls run_agent()
run_agent() → LLM decides tool → Python runs tool → LLM formats answer.
"""
@app.post("/ask")
async def ask_question(payload: dict):
    question = payload["question"]
    answer = run_agent(question)
    return {"answer": answer}



# Run server
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
