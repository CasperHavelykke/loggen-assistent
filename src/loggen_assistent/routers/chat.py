from fastapi import APIRouter, Depends
from ..models import ChatRequest, ChatResponse, Dag
from ..llm import spoerg
from .dage import hent_alle_dage

router = APIRouter(prefix="/chat")


@router.post("", tags=["chat"])
async def chat(request: ChatRequest, dage: list[Dag] = Depends(hent_alle_dage)) -> ChatResponse:
    return ChatResponse(svar=spoerg(request.spoergsmaal, dage))