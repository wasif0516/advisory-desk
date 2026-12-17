from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_current_user
from app.rag.llm import generate_answer
from app.rag.store import search
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(
    prefix="/chat", tags=["chat"], dependencies=[Depends(get_current_user)]
)


@router.post("", response_model=ChatResponse)
def chat(data: ChatRequest):
    hits = search(data.question, k=3)
    if not hits:
        return ChatResponse(
            answer="I could not find anything related. Please contact an advocate.",
            sources=[],
        )
    try:
        answer = generate_answer(data.question, hits)
    except Exception:
        raise HTTPException(status_code=502, detail="AI service is unavailable")
    return ChatResponse(answer=answer, sources=[h["source"] for h in hits])