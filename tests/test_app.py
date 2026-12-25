import hashlib

import app as mission_app
from app import create_app


def test_home():
    app = create_app({"TEAM_NAME": "Orbit"})
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Orbit" in response.data
    assert b"Launch locked" in response.data


def test_health():
    app = create_app({"TEAM_NAME": "Orbit"})
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_mission_unlock(monkeypatch):
    # Use a test-only password, so the real workshop words stay private.
    monkeypatch.setitem(
        mission_app.MISSION_HASHES, "1", hashlib.sha256(b"EXAMPLE").hexdigest()
    )
    client = create_app({"TEAM_NAME": "Orbit"}).test_client()
    wrong = client.post("/", data={"mission": "1", "code": "wrong"})
    assert wrong.status_code == 400
    assert b"Incorrect mission code" in wrong.data
    correct = client.post("/", data={"mission": "1", "code": "example"}, follow_redirects=True)
    assert correct.status_code == 200
    assert b"1 / 4 unlocked" in correct.data
    assert b"1 / 4 unlocked" in client.get("/").data
    assert b"Launch locked" in correct.data
