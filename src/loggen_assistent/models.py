from datetime import date

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class Dag(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)
    date: date
    kcal: int | None = None
    protein_g: int | None = None
    weight_kg: float | None = None
    sleep_hours: float | None = None
    sleep_quality: int | None = None
    mood: int | None = Field(default=None, ge=1, le=5)
    energy: int | None = Field(default=None, ge=1, le=5)
    did_exercise: bool | None = None
    exercise_intensity: str | None = None
    day_notes: str | None = None


class ChatRequest(BaseModel):
    spoergsmaal: str


class ChatResponse(BaseModel):
    svar: str
