"""Smoke tests for the notes service."""
from __future__ import annotations

from notes_service.app import create_app


def test_healthz():
    app = create_app()
    client = app.test_client()
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.get_json() == {"ok": True}


def test_create_and_read_note():
    app = create_app()
    client = app.test_client()
    r = client.post("/notes", json={"title": "hello", "body": "world"})
    assert r.status_code == 201
    note_id = r.get_json()["id"]
    r2 = client.get(f"/notes/{note_id}")
    assert r2.status_code == 200
    assert r2.get_json()["title"] == "hello"
