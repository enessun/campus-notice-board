import os
import sqlite3
from datetime import datetime, timezone

from . import config

CATEGORIES = ["general", "academic", "event", "lost-found"]


def connect():
    folder = os.path.dirname(os.path.abspath(config.DB_PATH))
    os.makedirs(folder, exist_ok=True)
    db = sqlite3.connect(config.DB_PATH)
    db.execute("""
        CREATE TABLE IF NOT EXISTS notices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            body TEXT NOT NULL,
            category TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    return db


def find_error(notice):
    if not isinstance(notice, dict):
        return "notice must be a JSON object"
    title = str(notice.get("title", "")).strip()
    body = str(notice.get("body", "")).strip()
    if title == "":
        return "title is required"
    if body == "":
        return "body is required"
    if len(title) > 120:
        return "title is too long"
    if len(body) > 2000:
        return "body is too long"
    if notice.get("category", "general") not in CATEGORIES:
        return "unknown category"
    return None


def add(notice):
    title = str(notice["title"]).strip()
    body = str(notice["body"]).strip()
    category = notice.get("category", "general")
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    db = connect()
    result = db.execute(
        "INSERT INTO notices (title, body, category, created_at) VALUES (?, ?, ?, ?)",
        (title, body, category, created_at),
    )
    db.commit()
    db.close()
    return {
        "id": result.lastrowid,
        "title": title,
        "body": body,
        "category": category,
        "created_at": created_at,
    }


def get_all():
    db = connect()
    rows = db.execute(
        "SELECT id, title, body, category, created_at FROM notices ORDER BY id DESC"
    ).fetchall()
    db.close()
    notices = []
    for row in rows:
        notices.append({
            "id": row[0],
            "title": row[1],
            "body": row[2],
            "category": row[3],
            "created_at": row[4],
        })
    return notices


def delete(notice_id):
    db = connect()
    result = db.execute("DELETE FROM notices WHERE id = ?", (notice_id,))
    db.commit()
    db.close()
    return result.rowcount == 1


def is_working():
    try:
        connect().close()
        return True
    except (sqlite3.Error, OSError):
        return False
