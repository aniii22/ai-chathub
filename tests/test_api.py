import os
os.environ["LLM_PROVIDER"] = "demo"
os.environ["DATABASE_PATH"] = "data/test_chathub.db"

from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db

init_db()  # create tables in the test database before any test runs
client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_chat_creates_session_and_saves_messages():
    response = client.post("/chat", json={"message": "Hello from test"})
    assert response.status_code == 200
    data = response.json()
    assert data["session_id"]
    assert "Hello from test" in data["reply"]
    history = client.get(f"/sessions/{data['session_id']}/messages")
    assert history.status_code == 200
    assert [m["role"] for m in history.json()["messages"]] == ["user", "assistant"]

def test_existing_session_reused():
    first = client.post("/chat", json={"message": "First"})
    sid = first.json()["session_id"]
    second = client.post("/chat", json={"message": "Second", "session_id": sid})
    assert second.status_code == 200
    assert second.json()["session_id"] == sid

def test_unknown_session_returns_404():
    response = client.post("/chat", json={"message": "Hello", "session_id": "missing-session"})
    assert response.status_code == 404

def test_empty_message_rejected():
    response = client.post("/chat", json={"message": "   "})
    assert response.status_code == 422

def test_failed_provider_does_not_save_unanswered_message(monkeypatch):
    from app import main as main_module
    from app.llm import LLMError

    sid = client.post("/chat", json={"message": "Before failure"}).json()["session_id"]

    async def failing_reply(message, history):
        raise LLMError("simulated provider outage")

    monkeypatch.setattr(main_module, "generate_reply", failing_reply)
    response = client.post("/chat", json={"message": "Will fail", "session_id": sid})
    assert response.status_code == 502

    history = client.get(f"/sessions/{sid}/messages").json()["messages"]
    assert [m["content"] for m in history if m["role"] == "user"] == ["Before failure"]
    assert len(history) == 2

def test_session_list_uses_first_user_message_as_title():
    sid = client.post("/chat", json={"message": "Title from first message"}).json()["session_id"]
    client.post("/chat", json={"message": "Later follow-up", "session_id": sid})
    sessions = client.get("/sessions").json()["sessions"]
    item = next(s for s in sessions if s["id"] == sid)
    assert item["title"] == "Title from first message"
