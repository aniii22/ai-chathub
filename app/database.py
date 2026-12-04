import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
from app.config import settings

def _connect():
    Path(settings.database_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.database_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with _connect() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )""")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
            role TEXT NOT NULL CHECK(role IN ('user','assistant')),
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_messages_session ON messages(session_id, id)")

def create_session():
    session_id = str(uuid4())
    now = datetime.now(timezone.utc).isoformat()
    with _connect() as conn:
        conn.execute("INSERT INTO sessions(id, created_at, updated_at) VALUES(?,?,?)", (session_id, now, now))
    return session_id

def session_exists(session_id: str) -> bool:
    with _connect() as conn:
        return conn.execute("SELECT 1 FROM sessions WHERE id=?", (session_id,)).fetchone() is not None

def save_message(session_id: str, role: str, content: str):
    now = datetime.now(timezone.utc).isoformat()
    with _connect() as conn:
        conn.execute("INSERT INTO messages(session_id, role, content, created_at) VALUES(?,?,?,?)",
                     (session_id, role, content, now))
        conn.execute("UPDATE sessions SET updated_at=? WHERE id=?", (now, session_id))

def get_history(session_id: str, limit: int = 40):
    with _connect() as conn:
        rows = conn.execute(
            "SELECT role, content, created_at FROM messages WHERE session_id=? ORDER BY id DESC LIMIT ?",
            (session_id, limit)
        ).fetchall()
    return [dict(row) for row in reversed(rows)]

def list_sessions(limit: int = 30):
    with _connect() as conn:
        rows = conn.execute(
            """SELECT s.id, s.created_at, s.updated_at,
               (SELECT content FROM messages m WHERE m.session_id=s.id AND m.role='user' ORDER BY m.id ASC LIMIT 1) AS title,
               (SELECT content FROM messages m WHERE m.session_id=s.id ORDER BY m.id DESC LIMIT 1) AS last_message
               FROM sessions s ORDER BY s.updated_at DESC LIMIT ?""", (limit,)
        ).fetchall()
    return [dict(row) for row in rows]

def delete_session(session_id: str):
    with _connect() as conn:
        cur = conn.execute("DELETE FROM sessions WHERE id=?", (session_id,))
        return cur.rowcount > 0
