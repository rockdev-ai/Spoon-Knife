"""Notes service Flask app."""
from __future__ import annotations

from flask import Flask, jsonify, request

from . import db, search


def create_app() -> Flask:
    app = Flask(__name__)
    db.init_db()

    @app.get("/healthz")
    def healthz():
        return {"ok": True}

    @app.post("/notes")
    def create_note():
        payload = request.get_json(force=True, silent=True) or {}
        title = (payload.get("title") or "").strip()
        body = (payload.get("body") or "").strip()
        if not title or not body:
            return jsonify({"error": "title and body are required"}), 400
        note_id = db.insert_note(title, body)
        return jsonify({"id": note_id}), 201

    @app.get("/notes/<int:note_id>")
    def read_note(note_id: int):
        note = db.get_note(note_id)
        if note is None:
            return jsonify({"error": "not found"}), 404
        return jsonify(note)

    @app.get("/notes")
    def list_notes_view():
        return jsonify(db.list_notes())

    @app.get("/notes/search")
    def search_notes_view():
        q = request.args.get("q", "")
        results = search.search_notes(q)
        return jsonify(results)

    @app.post("/admin/purge")
    def admin_purge_view():
        key = request.args.get("key", "")
        deleted = search.admin_purge(key)
        return jsonify({"deleted": deleted})

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000)
