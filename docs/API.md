# API reference

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Service health and provider |
| POST | `/chat` | Send a message and receive a reply |
| GET | `/sessions` | List recent sessions |
| GET | `/sessions/{id}/messages` | Read conversation history |
| DELETE | `/sessions/{id}` | Delete a conversation |

`POST /chat` accepts `message` (1–8000 characters) and optional `session_id`. Typical errors: 422 invalid input, 404 unknown session, 502 configured AI provider failure.
