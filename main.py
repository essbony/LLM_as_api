# ================ Installer ==============

# pip install fastapi\
# pip install fastapi[standard]
# uvicorn\
# pydantic\
# starlette\
# google-genai 
# python-jose

# ================= imports =============

import os
import asyncio
from fastapi import Depends
from oauth2 import get_user_identifier
from auth import apply_rate_limit
from fastapi import FastAPI
from pydantic import BaseModel
# from fastapi import APIRouter
from dotenv import load_dotenv

from ai.gemini import Gemini
from auth import apply_rate_limit

# ======================= Configs ======================

app = FastAPI(
    title="FIRST API",
    version="1.0.0"
)


def load_system_prompt():
    with open("system_prompt.md", "r") as f:
        return f.read()


load_dotenv()
api_key = os.getenv("Gemini_API_KEY")
system_prompt = load_system_prompt()


# create an instance of the Gemini class

ai_platform = Gemini(api_key=api_key, system_prompt=system_prompt)

# =================== API Endpoints =================

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str | None = None

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, user_id: str = Depends(get_user_identifier)):
    apply_rate_limit(user_id)
    response_text=await ai_platform.chat(request.prompt)
    return ChatResponse(response=response_text)

@app.get("/")
async def root():
    return {"message": "API is running...."}