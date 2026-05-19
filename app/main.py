from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .rag_chain import answer

app = FastAPI(title="AskMama RAG API")

origins = [
    "http://localhost:5176"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials = True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    question: str

@app.post("/ask")
def ask(req: AskRequest):
    result = answer(req.question)
    return result

@app.get("/health")
def health():
    return {"status": "ok"}