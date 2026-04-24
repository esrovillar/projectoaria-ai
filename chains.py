from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config import settings

def get_llm():
    """Crea la instancia del LLM según la configuración."""
    kwargs = {
        "model": settings.model_name,
        "temperature": settings.temperature,
        "max_tokens": settings.max_tokens,
        "base_url": settings.openai_base_url,
    }

    # Si no hay key, no mandamos una falsa (eso causa 401).
    if settings.openai_api_key:
        kwargs["api_key"] = settings.openai_api_key

    return ChatOpenAI(
        **kwargs
    )

def get_qa_chain():
    """Crea un chain de pregunta-respuesta."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", """Eres un asistente técnico experto en AI Engineering, Python y desarrollo de software.

Responde preguntas de forma clara, concisa y útil.
Si no sabes algo, dilo honestamente.
Usa ejemplos de código cuando sea útil."""),
        ("human", "{question}")
    ])

    llm = get_llm()
    chain = prompt | llm | StrOutputParser()
    return chain