from fastapi.testclient import TestClient
from loggen_assistent.main import app

client = TestClient(app)

def test_sundhed_status():
    response = client.get("/sundhed")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_hent_alle_dage():
    response = client.get("/dage")
    assert response.status_code == 200
    assert len(response.json()) == 4


def test_hent_dag_korret_giver_200():
    response = client.get("/dage/2026-11-25")
    assert response.status_code == 200
    assert response.json()["dato"] == "2026-11-25"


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