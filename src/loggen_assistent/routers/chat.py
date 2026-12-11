from typing import Annotated

from fastapi import APIRouter, Depends

from ..llm import spoerg
from ..models import ChatRequest, ChatResponse, Dag
from .dage import hent_alle_dage

router = APIRouter(prefix="/chat")


@router.post("", tags=["chat"])
async def chat(
    request: ChatRequest, dage: Annotated[list[Dag], Depends(hent_alle_dage)]
) -> ChatResponse:
    return ChatResponse(svar=spoerg(request.spoergsmaal, dage))
