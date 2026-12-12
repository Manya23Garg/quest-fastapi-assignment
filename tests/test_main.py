from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


def setup_function():
    main.quests.clear()
    main.next_quest_id = 1


def test_create_quest_success():
    response = client.post("/quests", json={"name": "Find the hidden key", "hearts": 2})
    assert response.status_code == 201
    assert response.json() == {
        "quest_id": 1,
        "name": "Find the hidden key",
        "hearts": 2,
    }


def test_get_existing_quest():
    created = client.post("/quests", json={"name": "Explore the castle", "hearts": 3})
    quest_id = created.json()["quest_id"]

    response = client.get(f"/quests/{quest_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Explore the castle"
    assert response.json()["hearts"] == 3


def test_unknown_quest_returns_404():
    response = client.get("/quests/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Quest not found"}


def test_hearts_below_range_is_rejected():
    response = client.post("/quests", json={"name": "Invalid quest", "hearts": 0})
    assert response.status_code == 422


def test_hearts_above_range_is_rejected():
    response = client.post("/quests", json={"name": "Invalid quest", "hearts": 4})
    assert response.status_code == 422
