from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/chat")
async def chat(req: ChatRequest):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": req.message}]
    )
    return {"response": response["message"]["content"]}