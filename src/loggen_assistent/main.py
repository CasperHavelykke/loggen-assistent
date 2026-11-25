from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()


class Dag(BaseModel):
    dato: date
    traening: str
    humoer: int = Field(ge=1, le=5)
    tags: list[str]


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/dage/{dato}")
async def hent_dag(dato: str):
    return {"dato": dato}


@app.get("/dage")
async def hent_dage(min_humoer: int | None = None):
    return {"min_humoer": min_humoer}


@app.post("/dage")
async def opret_dag(dag: Dag):
    return {"dag": dag}