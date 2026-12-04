# Frontend: HTML, CSS and JavaScript

HTML defines page structure; CSS controls visual presentation; JavaScript handles behavior. `fetch()` makes HTTP requests. `async/await` makes asynchronous code easier to read. `JSON.stringify()` converts a JavaScript object to JSON text; `response.json()` parses a JSON response.

The chat code uses `textContent` to display user and assistant text safely rather than inserting it as HTML. The UI shows a temporary “Thinking…” message while the request is pending and disables the send button to avoid duplicate submissions.
