# HTTP and REST APIs

HTTP is the request/response protocol used by a browser and server. A request contains a method, URL, headers and sometimes a body. A response contains a status code, headers and body.

- GET reads data: this project uses `GET /health` and `GET /sessions`.
- POST sends data or creates a resource: this project uses `POST /chat`.
- DELETE removes a resource: this project uses `DELETE /sessions/{id}`.
- JSON is a common structured format for request and response bodies.
- 200 means success; 404 means resource not found; 422 means invalid input; 502 means an upstream AI provider failed.

The browser calls `fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(...)})`. FastAPI receives the JSON and returns a JSON response.
