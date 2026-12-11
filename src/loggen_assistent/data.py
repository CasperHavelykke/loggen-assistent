import json
from pathlib import Path

from loggen_assistent.models import Dag


def laes_fil(fil: Path) -> list[Dag]:
    with open(fil, encoding="utf-8") as f:
        data = json.load(f)
        return [Dag.model_validate(d) for d in data["dayEntries"]]


def laes_dage(mappe: Path) -> list[Dag]:
    filer = list(mappe.glob("*.json"))
    alle = []
    for fil in filer:
        alle.extend(laes_fil(fil))
    return alle
