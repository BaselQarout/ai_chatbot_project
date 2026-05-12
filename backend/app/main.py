from fastapi import FastAPI
from pydantic import BaseModel

from app.gemini_service import get_ai_response
from app.database import init_db
from app.chat_repository import (
    create_chat,
    get_chats,
    get_messages,
    add_message,
    update_chat_title,
)

app = FastAPI()

init_db()


class ChatRequest(BaseModel):
    message: str


class ChatMessageRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "Backend is working"}


@app.post("/chats")
def create_new_chat():
    chat_id = create_chat()
    return {"chat_id": chat_id}


@app.get("/chats")
def list_chats():
    return {"chats": get_chats()}


@app.get("/chats/{chat_id}/messages")
def list_messages(chat_id: int):
    return {"messages": get_messages(chat_id)}


@app.post("/chats/{chat_id}/messages")
def send_message(chat_id: int, request: ChatMessageRequest):
    user_message = request.message

    add_message(chat_id, "user", user_message)

    reply = get_ai_response(user_message)

    add_message(chat_id, "assistant", reply)

    # Optional: rename chat using first user message
    existing_messages = get_messages(chat_id)
    if len(existing_messages) == 2:
        title = user_message[:40]
        update_chat_title(chat_id, title)

    return {
        "reply": reply
    }