# notes-service

A tiny Flask-based notes service used as the demo target for the PR Review Agent.

## Run

```bash
pip install -r requirements.txt
python -m notes_service.app
```

## Endpoints

- `GET /healthz`
- `POST /notes` `{ "title": str, "body": str }`
- `GET /notes/<id>`
- `GET /notes` (list)

Backed by SQLite for the demo.
