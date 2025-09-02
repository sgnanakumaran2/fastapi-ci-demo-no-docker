from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_chat_echo():
    r = client.post("/chat", json={"message": "  hello  "})
    assert r.status_code == 200
    assert r.json()["reply"] == "Echo: hello"
