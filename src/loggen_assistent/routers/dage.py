from fastapi import HTTPException, Depends, APIRouter
from datetime import date
from ..models import Dag
from ..config import settings
from ..data import laes_dage

router = APIRouter(prefix="/dage")


def hent_alle_dage() -> list[Dag]:
    return laes_dage(settings.data_mappe)


@router.get("/{dato}", tags=["dage"])
async def hent_dag(dato: date, dage: list[Dag] = Depends(hent_alle_dage)) -> Dag:
    for d in dage:
        if d.date == dato:
            return d
    raise HTTPException(status_code=404, detail=f"Day {dato} not found")


@router.get("", tags=["dage"])
async def hent_dage(min_mood: int | None = None, dage: list[Dag] = Depends(hent_alle_dage)) -> list[Dag]:
    if min_mood is None:
        return dage
    return [d for d in dage if d.mood >= min_mood]


@router.post("", tags=["dage"])
async def opret_dag(dag: Dag, dage: list[Dag] = Depends(hent_alle_dage)) -> Dag:
    return dag