# AI ChatHub – Intelligent Conversational AI

A session-based web chat application built with **Python, FastAPI, LangChain, HTML, CSS, JavaScript and SQLite**.

## Features
- Responsive browser-based chat interface.
- FastAPI `POST /chat` and `GET /health` endpoints.
- Session IDs to keep conversations separate.
- SQLite persistence for sessions and messages.
- Load recent conversations and continue an earlier chat.
- Demo provider works without API credentials.
- Optional real model providers: OpenAI and local Ollama through LangChain.
- Input validation, structured JSON responses, HTTP errors and automated tests.

## Requirements
- Python 3.10+ (Python 3.11 recommended)
- Windows PowerShell, macOS or Linux
- Internet only if installing packages / using OpenAI. Ollama runs locally.

## Run on Windows PowerShell
```powershell
cd path\to\AI-ChatHub-Set1
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000. API docs: http://127.0.0.1:8000/docs.

If PowerShell blocks activation, run this for the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Configure a real AI provider
The default `LLM_PROVIDER=demo` is an explicitly labelled demo mode. It proves the API and persistence flow but does not call an AI model.

**OpenAI:** set `LLM_PROVIDER=openai`, `OPENAI_API_KEY=your-key`, and optionally `OPENAI_MODEL=gpt-4o-mini` in `.env`. Keep keys private; never commit `.env`.

**Ollama:** install and start Ollama, download a model such as `llama3.2`, then set `LLM_PROVIDER=ollama` and `OLLAMA_MODEL=llama3.2`.

Restart Uvicorn after editing `.env`.

## API
### `GET /health`
Returns application status and configured provider.

### `POST /chat`
Request:
```json
{"message":"Explain REST APIs","session_id":null}
```
Response:
```json
{"session_id":"generated-uuid","reply":"...","provider":"demo","messages_saved":true}
```
Send the returned `session_id` with the next message to continue the same conversation. Omit it or pass `null` to start a new session.

### `GET /sessions`
Lists recent conversations.

### `GET /sessions/{session_id}/messages`
Returns saved messages in chronological order.

### `DELETE /sessions/{session_id}`
Deletes a conversation and its messages.

## Run tests
```powershell
pytest -q
```

## Project structure
```text
AI-ChatHub-Set1/
├── app/
│   ├── config.py       # Environment-based configuration
│   ├── database.py     # SQLite persistence
│   ├── llm.py          # Demo/OpenAI/Ollama provider adapter
│   ├── main.py         # FastAPI routes and app setup
│   └── schemas.py      # Pydantic request/response models
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── tests/test_api.py
├── data/               # Database created at runtime
├── .env.example
└── requirements.txt
```

## Assignment coverage (Set 1 – L1-02)
- Chat API: `POST /chat`, `GET /health`, JSON request/response, validation and HTTP errors.
- Session-based conversation handling: generated session ID, SQLite history and session continuation.
- Web UI: browser chat, API-driven messaging, loading state, recent chat list and configurable API base URL.
- Tests and documentation included.

## Limitations / production hardening
This is an evaluation-ready starter implementation, not a production medical or enterprise chat service. Before production: add authentication and per-user session authorization, rate limiting, CSRF strategy if cookie auth is introduced, retention controls, structured logging, secret management, migrations, and deployment monitoring.
