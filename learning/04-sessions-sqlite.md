# Sessions and SQLite

A session represents one conversation. Its UUID is sent back to the browser and stored in localStorage. The next request includes that ID so the backend can append messages to the same conversation.

SQLite is a lightweight relational database stored in a local file. `sessions` stores conversation metadata; `messages` stores ordered user and assistant content. A foreign key links each message to its session. The backend checks that a supplied session exists before accepting a message.

The browser's localStorage is only a convenience for remembering the active session on that browser. The actual conversation history is stored in SQLite on the server.
