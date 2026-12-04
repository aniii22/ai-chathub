# AI ChatHub – Interview Guide

## 60-second project explanation
“I built AI ChatHub, a session-based conversational web application. The frontend uses HTML, CSS and JavaScript. It sends messages as JSON to a Python FastAPI backend. FastAPI validates the request with Pydantic, creates or verifies a conversation session, loads previous messages from SQLite, and calls an LLM provider through a LangChain adapter. The response is stored in SQLite and returned to the browser. I also implemented health checks, input validation, error handling and Pytest API tests. The app has a demo mode for local testing and optional OpenAI/Ollama configuration.”

## Technical questions
1. **What is FastAPI?** A Python framework for building APIs with validation and automatic OpenAPI documentation.
2. **What is an API?** A defined interface through which software systems communicate.
3. **What is REST?** An architectural style that uses resources and standard HTTP methods.
4. **GET vs POST?** GET retrieves data; POST submits data or creates/processes a resource.
5. **What is JSON?** A text format for structured data exchange.
6. **What is Pydantic?** A Python validation library used by FastAPI for request and response models.
7. **What is an HTTP status code?** A numeric result category for a request.
8. **What does 200 mean?** The request succeeded.
9. **What does 404 mean?** The requested resource was not found.
10. **What does 422 mean?** The request data failed validation.
11. **What does 502 mean here?** The configured upstream AI provider failed.
12. **What is a session?** A server-recognized identifier grouping related requests into one conversation.
13. **Why use UUID?** It provides a practically unique, hard-to-guess identifier.
14. **Why store chat history?** To reload conversations and provide context to the model.
15. **Why SQLite?** It is simple, file-based and sufficient for a small evaluation app.
16. **What is a primary key?** A column uniquely identifying a database row.
17. **What is a foreign key?** A constraint linking a row to another table.
18. **What is an index?** A data structure that speeds up selected queries.
19. **What is an LLM?** A model trained to understand and generate language.
20. **What is a prompt?** Instructions and context sent to a model.
21. **Why include conversation history?** It enables contextual follow-up answers.
22. **What is LangChain?** A framework that provides abstractions for working with LLMs and related components.
23. **What is ChatOpenAI?** LangChain's chat-model integration for OpenAI.
24. **What is Ollama?** A tool for running supported language models locally.
25. **Why have a provider adapter?** It keeps provider-specific code separate from API routes.
26. **What is async/await?** Python syntax for cooperative asynchronous operations.
27. **Why use async for model calls?** Network calls wait for external services; async can avoid blocking the event loop.
28. **What is CORS?** Browser security policy controlling cross-origin requests.
29. **What is input validation?** Checking incoming data before processing it.
30. **Why limit message length?** To reduce accidental oversized requests and resource misuse.
31. **What is an environment variable?** Configuration supplied outside source code.
32. **Why not commit API keys?** Anyone with repository access could misuse the secret.
33. **What is localStorage?** Browser storage that persists key/value data across reloads.
34. **Is localStorage the database?** No. It remembers the active session ID; SQLite stores conversation records.
35. **What is fetch()?** Browser API for making network requests.
36. **What is DOM?** The browser's object representation of the HTML document.
37. **Why use textContent?** It displays text without interpreting it as HTML, reducing injection risk.
38. **What is Pytest?** A Python testing framework.
39. **What is TestClient?** A FastAPI/Starlette helper for testing an app without starting a real server.
40. **What is a unit test?** A test focused on a small unit of behavior.
41. **What is an integration test?** A test that checks components working together.
42. **What is Uvicorn?** An ASGI server used to run FastAPI.
43. **What is ASGI?** An interface standard between asynchronous Python web applications and servers.
44. **What is OpenAPI?** A machine-readable specification describing HTTP APIs.
45. **Where are API docs?** At `/docs` when the FastAPI app is running.
46. **What is middleware?** Code that processes requests/responses around route handlers.
47. **Why use CORS middleware?** To configure which browser origins may call the API.
48. **What is a database transaction?** A group of operations treated as one logical unit.
49. **Why use parameterized SQL?** To keep values separate from SQL syntax and reduce SQL injection risk.
50. **What is cascading delete?** Deleting dependent child rows when a parent row is deleted.
51. **What is a 422 response?** A validation failure response.
52. **What is error handling?** Returning useful controlled failures rather than crashing unexpectedly.
53. **What is logging?** Recording events and diagnostic information.
54. **What is Git?** A distributed version control system.
55. **What is GitHub?** A hosted platform for Git repositories and collaboration.
56. **What belongs in .gitignore?** Generated files, local secrets, virtual environments and local databases.
57. **What is a virtual environment?** An isolated Python dependency environment.
58. **Why use requirements.txt?** To document/install project dependencies.
59. **What is modular architecture?** Separating responsibilities into focused modules.
60. **What would you improve for production?** Authentication, per-user authorization, rate limits, logging, migrations, monitoring and retention policies.

## Scenario-based questions
1. **A user sends a session ID that does not exist.** Return 404 and ask the client to start a new chat.
2. **The message is empty.** Reject it with 422 validation/error response.
3. **The AI provider is down.** Return a controlled 502 response and avoid pretending a response was generated.
4. **The server restarts. Does history disappear?** No, SQLite persists on disk unless the database file is removed.
5. **The browser refreshes. How does it reopen the chat?** It reads the active session ID from localStorage and fetches saved messages.
6. **Two users share a session ID. What is missing?** Authentication and ownership checks; add them before production.
7. **A user sends a very large message.** Enforce request size and message length limits.
8. **The API key appears on GitHub.** Revoke/rotate it immediately and remove it from repository history where possible.
9. **The UI shows duplicate messages.** Inspect submit event handling and disable duplicate sends while a request is pending.
10. **A chat history is out of order.** Query messages by their increasing database ID or timestamp.
11. **Database file cannot be written.** Check directory permissions and configured database path.
12. **CORS error appears.** Verify the browser origin and configured allowed origins.
13. **The frontend cannot reach the API.** Check server process, API base URL, network and browser console.
14. **Tests pass but manual UI fails.** Test the browser integration separately and inspect network requests.
15. **An HTML script is sent as a message.** Render it with textContent, not innerHTML.
16. **Provider setting is misspelled.** Validate supported provider names and return a clear configuration error.
17. **Model responses are slow.** Add timeout handling, streaming and clear loading UI.
18. **History grows very large.** Paginate and define retention/archiving policy.
19. **A conversation must be deleted.** Delete the session and ensure related messages cascade-delete.
20. **How would you scale this app?** Use PostgreSQL, authentication, multiple API workers, caching/queues where justified, observability and horizontal deployment.

## Project-specific questions
1. Why did you choose FastAPI?
2. Explain the complete flow from clicking Send to seeing the AI response.
3. What are the responsibilities of `main.py`, `database.py`, `llm.py` and `schemas.py`?
4. How is a new session created?
5. How is an existing session continued?
6. Where is the chat history stored?
7. What happens if an AI provider fails?
8. How do you configure OpenAI?
9. How do you run the app in demo mode?
10. How would you add authentication and user-specific chat access?

## Be honest in the interview
Explain which provider you actually configured and tested. Demo mode is not a real AI model call. Do not claim production readiness or features you have not implemented and verified.
