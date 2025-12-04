from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langgraph.graph import LangGraphAgent
from utils.rag_loader import build_rag_index
import uvicorn
import asyncio


app = FastAPI(title="Billing Chatbot - LangGraph POC")
agent = LangGraphAgent()
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://127.0.0.1:5500",  # your frontend origin
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# on startup build RAG index (so retrieval works)
@app.on_event("startup")
async def startup_event():
    # index rag docs
    build_rag_index()

class ChatRequest(BaseModel):
    user_id: str
    message: str

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        result = await agent.handle(req.user_id, req.message)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class DisputeRequest(BaseModel):
    user_id: str
    issue: str

@app.post("/api/dispute")
async def dispute_endpoint(req: DisputeRequest):
    ticket = agent.create_dispute(req.user_id, req.issue)
    return ticket

@app.get("/health")
def health():
    return {"status": "ok"}
