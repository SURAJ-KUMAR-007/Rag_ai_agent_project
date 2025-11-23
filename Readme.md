# GenAI Agent – Tools + RAG (FastAPI + Ollama + Streamlit)

## Overview

This project is an individual GenAI assignment that demonstrates:

- An **AI Agent** that uses:
  - Local LLM via **Ollama** (`llama3.2`, `phi3:mini`)
  - Tool calling (calculator, weather, JSON search, RAG)
  - LLM-based tool selection (agent decides which tool to use)
- **RAG (Retrieval-Augmented Generation)** using **ChromaDB**
- **FastAPI** backend + **Streamlit** frontend

## Features

- Upload a document → stored in ChromaDB as embeddings
- Ask free-form questions from the UI
- Agent can:
  - Use calculator tool for math (e.g. `evaluate (3+3)*3`)
  - Use weather tool (mock) for city weather
  - Use JSON search tool for small KB facts
  - Use `rag_search` tool for questions related to uploaded docs
  - Fall back to plain LLM chat when no tool is needed

## Tech Stack

- Python 3.12
- FastAPI + Uvicorn
- Ollama (local LLM: `llama3.2`, `phi3:mini`)
- LangChain (text splitters)
- ChromaDB (vector DB)
- Streamlit (frontend)
- Tools: calculator, weather (mock), JSON search, RAG search

## Setup

```bash
git clone <repo>
cd backend
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt   # if you export one
# or:
pip install fastapi uvicorn langchain chromadb langchain-text-splitters python-multipart ollama streamlit requests
```

# 1. Start backend + streamlit (if you made full script)

start_full_project.bat

# OR run manually:

cd backend
start_backend.bat # starts FastAPI

# in another cmd window

cd backend
streamlit run streamlit_app.py

# How It Works (High Level)

## /upload

- Streamlit sends file to FastAPI.
- Backend reads text, splits into chunks.
- ChromaDB stores chunks + embeddings.

## /ask

- Streamlit sends { "question": "..." }.
- agent.run_agent():
- Calls LLM with a tool-selection prompt → gets JSON { tool, arguments }.
- Runs the selected Python tool:
- calculator_tool, weather_tool, search_tool, or rag_search_tool.
- Sends tool result + original question back to LLM to format final answer.
