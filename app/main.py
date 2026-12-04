from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.config import settings
from app.database import init_db, create_session, session_exists, save_message, get_history, list_sessions, delete_session
from app.schemas import ChatRequest, ChatResponse, HealthResponse
from app.llm import generate_reply, LLMError

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title=settings.app_name, version="1.0.0",
              description="Session-based conversational AI chat API", lifespan=lifespan)

origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins or ["*"], allow_credentials=True,
                   allow_methods=["GET", "POST", "DELETE"], allow_headers=["*"])

@app.get("/health", response_model=HealthResponse)
async def health():
    return {"status": "ok", "app": settings.app_name, "provider": settings.llm_provider}

@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=422, detail="Message cannot be empty.")
    session_id = payload.session_id
    if session_id and not session_exists(session_id):
        raise HTTPException(status_code=404, detail="Chat session not found. Start a new chat.")
    if not session_id:
        session_id = create_session()

    history = get_history(session_id)
    try:
        reply, provider = await generate_reply(message, history)
    except LLMError as exc:
        # Nothing is saved on failure, so the history never holds an unanswered user message.
        raise HTTPException(status_code=502, detail=str(exc))
    save_message(session_id, "user", message)
    save_message(session_id, "assistant", reply)
    return ChatResponse(session_id=session_id, reply=reply, provider=provider)

@app.get("/sessions")
async def sessions():
    return {"sessions": list_sessions()}

@app.get("/sessions/{session_id}/messages")
async def session_messages(session_id: str):
    if not session_exists(session_id):
        raise HTTPException(status_code=404, detail="Chat session not found.")
    return {"session_id": session_id, "messages": get_history(session_id, limit=200)}

@app.delete("/sessions/{session_id}")
async def remove_session(session_id: str):
    if not delete_session(session_id):
        raise HTTPException(status_code=404, detail="Chat session not found.")
    return {"deleted": True, "session_id": session_id}

@app.get("/")
async def index():
    return FileResponse(Path(__file__).parent.parent / "frontend" / "index.html")

app.mount("/static", StaticFiles(directory=Path(__file__).parent.parent / "frontend"), name="static")
