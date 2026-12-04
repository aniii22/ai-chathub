# Pydantic and JSON

JSON represents data using objects, arrays, strings, numbers, booleans and null. Pydantic validates incoming data against Python model definitions.

`ChatRequest` requires a non-empty `message` up to 8000 characters and allows an optional `session_id`. If invalid JSON data is supplied, FastAPI/Pydantic returns HTTP 422 before the route runs. `ChatResponse` defines the stable response shape so frontend code knows where to find `session_id`, `reply` and `provider`.
