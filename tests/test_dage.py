from fastapi.testclient import TestClient

from loggen_assistent.main import app
from loggen_assistent.models import Dag
from loggen_assistent.routers import chat
from loggen_assistent.routers.dage import hent_alle_dage

client = TestClient(app)


def eksempel_dage() -> list[Dag]:
    return [
        Dag(date="2026-01-01", did_exercise="true", exercise_intensity="let", mood=3),
        Dag(date="2026-01-02", did_exercise="false", exercise_intensity="", mood=1),
        Dag(
            date="2026-01-03", did_exercise="true", exercise_intensity="mellem", mood=5
        ),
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
    response = client.post(
        "/dage", json={"date": "2026-12-07", "exercise_intensity": "light", "mood": 9}
    )
    assert response.status_code == 422


def test_mood_4_giver_200():
    response = client.post(
        "/dage", json={"date": "2026-12-07", "exercise_intensity": "light", "mood": 4}
    )
    assert response.status_code == 200
    assert response.json()["mood"] == 4


def test_fra_filter():
    response = client.get("/dage?fra=2026-01-02")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_til_filter():
    response = client.get("/dage?til=2026-01-02")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_til_fra_filter():
    response = client.get("/dage?fra=2026-01-02&til=2026-01-02")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_mood_til_filter():
    response = client.get("/dage?min_mood=3&til=2026-01-02")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_did_exercise_true_filter():
    response = client.get("/dage?did_exercise=true")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_did_exercise_false_filter():
    response = client.get("/dage?did_exercise=false")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_chat_giver_svar(monkeypatch):
    monkeypatch.setattr(chat, "spoerg", lambda spoergsmaal, dage: "fake svar")
    response = client.post("/chat", json={"spoergsmaal": "..."})
    assert response.status_code == 200
    assert response.json()["svar"] == "fake svar"


def test_chat_uden_spoergsmaal_giver_422():
    response = client.post("/chat", json={})
    assert response.status_code == 422
