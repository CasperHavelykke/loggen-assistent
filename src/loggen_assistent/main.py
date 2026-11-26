from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date
from fastapi import FastAPI, HTTPException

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


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/dage/{dato}")
async def hent_dag(dato: date) -> Dag:
    for d in DAGE:
        if d.dato == dato:
            return d
    raise HTTPException(status_code=404, detail=f"Day {dato} not found")


@app.get("/dage")
async def hent_dage(min_humoer: int | None = None) -> list[Dag]:
    if min_humoer is None:
        return DAGE
    return [d for d in DAGE if d.humoer >= min_humoer]


@app.post("/dage")
async def opret_dag(dag: Dag) -> Dag:
    return dag