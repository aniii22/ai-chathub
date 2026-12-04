# Testing and Git

Pytest discovers test functions named `test_*`. The API tests check health, session creation, persistence, session reuse and invalid sessions. Run `pytest -q` from the project root.

Git records source-code changes. Typical workflow: `git init`, `git add .`, `git commit -m "Build AI ChatHub"`, create a GitHub repository, add its remote, then push. Before committing, verify `.env` is ignored and contains no secrets. Do not publish API keys, database files or personal data.
