from pydantic import BaseModel, Field
from datetime import datetime

class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=5, max_length=1000)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "question": "¿Qué es FastAPI y cómo se integra con LangChain?"
                }
            ]
        }
    }

class AssistantResponse(BaseModel):
    answer: str
    model_used: str
    tokens_used: int
    timestamp: datetime