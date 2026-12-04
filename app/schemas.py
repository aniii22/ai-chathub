from pydantic import BaseModel, Field
from typing import Literal

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    session_id: str | None = None

class ChatResponse(BaseModel):
    session_id: str
    reply: str
    provider: str
    messages_saved: bool = True

class HealthResponse(BaseModel):
    status: Literal["ok"]
    app: str
    provider: str
