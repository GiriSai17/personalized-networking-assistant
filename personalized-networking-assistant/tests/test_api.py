from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"]


def test_generate_conversation():
    response = client.post(
        "/generate-conversation",
        json={
            "bio": "AI engineer",
            "event_description": "Artificial intelligence conference",
            "interests": ["Robotics"]
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "themes" in data
    assert "starters" in data
    assert isinstance(data["themes"], list)
    assert isinstance(data["starters"], list)
    assert len(data["themes"]) > 0
    assert len(data["starters"]) > 0