from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from ..config import settings
from ..data import laes_dage
from ..models import Dag

router = APIRouter(prefix="/dage")


def hent_alle_dage() -> list[Dag]:
    return laes_dage(settings.data_mappe)


@router.get("/{dato}", tags=["dage"])
async def hent_dag(
    dato: date, dage: Annotated[list[Dag], Depends(hent_alle_dage)]
) -> Dag:
    for d in dage:
        if d.date == dato:
            return d
    raise HTTPException(status_code=404, detail=f"Day {dato} not found")


@router.get("", tags=["dage"])
async def hent_dage(
    dage: Annotated[list[Dag], Depends(hent_alle_dage)],
    min_mood: int | None = None,
    fra: date | None = None,
    til: date | None = None,
    did_exercise: bool | None = None,
) -> list[Dag]:
    resultat = dage
    if min_mood is not None:
        resultat = [d for d in resultat if d.mood >= min_mood]
    if fra is not None:
        resultat = [d for d in resultat if fra <= d.date]
    if til is not None:
        resultat = [d for d in resultat if til >= d.date]
    if did_exercise is not None:
        resultat = [d for d in resultat if d.did_exercise == did_exercise]
    return resultat


@router.post("", tags=["dage"])
async def opret_dag(
    dag: Dag, dage: Annotated[list[Dag], Depends(hent_alle_dage)]
) -> Dag:
    return dag
