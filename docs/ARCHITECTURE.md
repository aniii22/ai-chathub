# Architecture

1. Browser renders `frontend/index.html`, styles and JavaScript.
2. JavaScript sends JSON to FastAPI `POST /chat`.
3. FastAPI validates input with Pydantic.
4. A session is created or an existing session is checked.
5. Previous messages are loaded from SQLite and passed to the provider adapter.
6. `app.llm` selects demo, OpenAI LangChain, or Ollama LangChain.
7. User message and assistant response are persisted in SQLite.
8. Structured JSON response returns the session ID and reply to the browser.

## Main data model
- `sessions`: one row per conversation.
- `messages`: ordered user/assistant messages, linked to a session with a foreign key.

## Request flow
`Browser → fetch() → FastAPI route → Pydantic → SQLite history → LLM adapter → SQLite save → JSON response → Browser UI`
