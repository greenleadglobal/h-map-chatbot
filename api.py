from fastapi import FastAPI
from pydantic import BaseModel

from backend.chatbot import get_chatbot_response  # adjust import if needed

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/chat")
async def chat(query: Query):
    answer = get_chatbot_response(query.question)
    return {
        "reply": answer
    }
