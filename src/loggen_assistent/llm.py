import anthropic

from .config import settings
from .models import Dag

client = anthropic.Anthropic(api_key=settings.anthropic_api_key)


def spoerg(spoergsmaal: str, dage: list[Dag]) -> str:
    dage_tekst = "\n".join(d.model_dump_json() for d in dage)
    system = (
        "Du er assistent for brugerens Loggen-data. Svar kort på dansk.\n\nDage:\n"
        + dage_tekst
    )
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        system=system,
        messages=[{"role": "user", "content": spoergsmaal}],
    )
    for blok in response.content:
        if blok.type == "text":
            return blok.text
