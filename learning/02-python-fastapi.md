# Python and FastAPI

Python is the backend programming language. A function groups reusable instructions. A module is a Python file; a package is a folder of modules (here `app/`).

FastAPI is a Python framework for creating HTTP APIs. `@app.get('/health')` registers a function as a GET route. `async def` defines an asynchronous function, useful when awaiting network I/O such as an LLM call. `HTTPException` returns a controlled HTTP error.

Run the server with `uvicorn app.main:app --reload`: Uvicorn imports the `app` object from `app.main` and serves it locally. `--reload` restarts the development server when source files change.
