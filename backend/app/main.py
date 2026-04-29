from fastapi import FastAPI
from pydantic import BaseModel
from app.gemini_service import get_ai_response

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "Backend is working"}


@app.post("/chat")
def chat(request: ChatRequest):
    reply = get_ai_response(request.message)

    return {
        "reply": reply
    }