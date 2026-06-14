import os
import uvicorn
from fastapi import FastAPI
from langserve import add_routes
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

app = FastAPI(
    title="Langchain Server",
    version="1.0"
)

if not groq_api_key:
    raise ValueError("❌ GROQ_API_KEY non trouvée dans le fichier .env")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=1000,
    api_key=groq_api_key
)

# ===================== PROMPTS ===========================

prompt1 = ChatPromptTemplate.from_template(
    "Rédige un essai clair et bien structuré d'environ 150 mots sur le sujet suivant : {topic}"
)

prompt2 = ChatPromptTemplate.from_template(
    "Écris un beau poème d'environ 100 mots sur le sujet : {topic}"
)


# ===================== ROUTES =====================

add_routes(
    app, 
    prompt1 | llm,
     path="/essay"
     )

add_routes(
    app,
    prompt2 | llm,
    path="/poem",
    )

if __name__ == "__main__":
    
    uvicorn.run(app, host="0.0.0.0", port=8000)