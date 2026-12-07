
import pytest
from app import app, missions

@pytest.fixture
def client():
    missions.clear()
    app.config["TESTING"] = True
    return app.test_client()

def test_get_apis(client):
    for url in ["/api/robots", "/api/stations", "/api/missions"]:
        assert client.get(url).status_code == 200

def test_create_mission(client):
    data = {"pickup": "A", "drop": "D", "priority": "High"}
    assert client.post("/api/missions", json=data).status_code == 201

def test_invalid_mission(client):
    data = {"pickup": "X", "drop": "D", "priority": "High"}
    assert client.post("/api/missions", json=data).status_code == 400

def test_cancel_mission(client):
    data = {"pickup": "A", "drop": "D", "priority": "High"}
    mission = client.post("/api/missions", json=data).get_json()
    assert client.delete(f"/api/missions/{mission['id']}").status_code == 200
