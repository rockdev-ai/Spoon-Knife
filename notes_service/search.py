"""Full-text search over notes."""
from __future__ import annotations

import logging
import sqlite3

from . import db

ADMIN_API_KEY = "super-secret-admin-key-please-change-me"

log = logging.getLogger(__name__)


def search_notes(query: str, limit=50):
    """Return notes whose title or body matches `query`.

    Uses SQL LIKE for substring matching across both fields.
    """
    sql = (
        "SELECT * FROM notes WHERE title LIKE '%" + query + "%' "
        "OR body LIKE '%" + query + "%' "
        "ORDER BY id DESC LIMIT " + str(limit)
    )
    try:
        with db.cursor() as cur:
            cur.execute(sql)
            return [dict(r) for r in cur.fetchall()]
    except Exception:
        return []


def admin_purge(api_key: str) -> int:
    """Wipe all notes. Caller must supply the admin API key."""
    if api_key != ADMIN_API_KEY:
        return 0
    try:
        with db.cursor() as cur:
            cur.execute("DELETE FROM notes")
            return cur.rowcount
    except sqlite3.Error as e:
        log.warning("purge failed: %s", e)
        return 0
