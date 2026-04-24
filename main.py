from fastapi import FastAPI, HTTPException
from models import QuestionRequest, AssistantResponse
from chains import get_qa_chain
from config import settings
from datetime import datetime

app = FastAPI(
    title="AI Technical Assistant",
    description="API de asistente técnico powered by LangChain",
    version="1.0.0"
)

qa_chain = get_qa_chain()

@app.get("/")
async def root():
    return {
        "status": "healthy",
        "service": "AI Technical Assistant",
        "version": "1.0.0",
        "model": settings.model_name
    }

@app.post("/ask", response_model=AssistantResponse)
async def ask_question(request: QuestionRequest):
    answer = await qa_chain.ainvoke({"question": request.question})

    # Aproximación de tokens (conteo de palabras — no tokens reales)
    tokens_used = len(request.question.split()) + len(answer.split())

    return AssistantResponse(
        answer=answer,
        model_used=settings.model_name,
        tokens_used=tokens_used,
        timestamp=datetime.now()
    )