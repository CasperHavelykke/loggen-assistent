from fastapi.testclient import TestClient
from loggen_assistent.main import app
from loggen_assistent.routers.dage import hent_alle_dage
from loggen_assistent.models import Dag

client = TestClient(app)


def eksempel_dage() -> list[Dag]:
    return [
        Dag(date="2026-01-01", exercise_intensity="let", mood=3),
        Dag(date="2026-01-02", exercise_intensity="haard", mood=1),
        Dag(date="2026-01-03", exercise_intensity="mellem", mood=5),
    ]


app.dependency_overrides[hent_alle_dage] = eksempel_dage


def test_sundhed_status():
    response = client.get("/sundhed")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_hent_alle_dage():
    response = client.get("/dage")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_hent_dag_korret_giver_200():
    response = client.get("/dage/2026-01-01")
    assert response.status_code == 200
    assert response.json()["date"] == "2026-01-01"


def test_ukendt_dato_giver_404():
    response = client.get("/dage/1999-01-01")
    assert response.status_code == 404


def test_mood_over_5_giver_422():
    response = client.post("/dage", json={"date": "2026-12-07", "exercise_intensity": "light", "mood": 9})
    assert response.status_code == 422
    

def test_mood_4_giver_200():
    response = client.post("/dage", json={"date": "2026-12-07", "exercise_intensity": "light", "mood": 4})
    assert response.status_code == 200
    assert response.json()["mood"] == 4