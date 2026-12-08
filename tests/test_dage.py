from fastapi.testclient import TestClient
from loggen_assistent.main import app
from loggen_assistent.routers.dage import hent_alle_dage
from loggen_assistent.models import Dag

client = TestClient(app)


def testdage() -> list[Dag]:
    return [
        Dag(dato="2026-01-01", traening="let", humoer=3, tags=["roeket", "loggen"]),
        Dag(dato="2026-01-02", traening="haard", humoer=1, tags=["maling", "pejling"]),
        Dag(dato="2026-01-03", traening="mellem", humoer=5, tags=["morgen"]),
    ]


app.dependency_overrides[hent_alle_dage] = testdage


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
    assert response.json()["dato"] == "2026-01-01"


def test_ukendt_dato_giver_404():
    response = client.get("/dage/1999-01-01")
    assert response.status_code == 404


def test_humoer_over_5_giver_422():
    response = client.post("/dage", json={"dato": "2026-12-07", "traening": "let", "humoer": 9, "tags": []})
    assert response.status_code == 422
    

def test_humoer_4_giver_200():
    response = client.post("/dage", json={"dato": "2026-12-07", "traening": "let", "humoer": 4, "tags": []})
    assert response.status_code == 200
    assert response.json()["humoer"] == 4