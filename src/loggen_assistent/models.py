from pydantic import BaseModel, Field
from datetime import date


class Dag(BaseModel):
    dato: date
    traening: str
    humoer: int = Field(ge=1, le=5)
    tags: list[str]
