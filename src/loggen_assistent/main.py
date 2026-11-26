from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date
from fastapi import FastAPI, HTTPException
from fastapi import Depends, FastAPI

app = FastAPI()


class Dag(BaseModel):
    dato: date
    traening: str
    humoer: int = Field(ge=1, le=5)
    tags: list[str]


DAGE = [
    Dag(dato="2026-11-24", traening="let", humoer=4, tags=["morgen"]),
    Dag(dato="2026-11-25", traening="mellem", humoer=4, tags=["maling", "pejling"]),
    Dag(dato="2026-11-26", traening="let", humoer=5, tags=["roeket", "loggen", "jobsoegning"]),
    Dag(dato="2026-11-27", traening="haard", humoer=1, tags=["maling", "loggen"]),
]


def hent_alle_dage() -> list[Dag]:
    return DAGE


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/dage/{dato}")
async def hent_dag(dato: date, dage: list[Dag] = Depends(hent_alle_dage)) -> Dag:
    for d in dage:
        if d.dato == dato:
            return d
    raise HTTPException(status_code=404, detail=f"Day {dato} not found")


@app.get("/dage")
async def hent_dage(min_humoer: int | None = None, dage: list[Dag] = Depends(hent_alle_dage)) -> list[Dag]:
    if min_humoer is None:
        return dage
    return [d for d in dage if d.humoer >= min_humoer]


@app.post("/dage")
async def opret_dag(dag: Dag, dage: list[Dag] = Depends(hent_alle_dage)) -> Dag:
    return dag