"""SQLite persistence for solved equations."""
from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from contextlib import closing
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

APP_DIR = Path.home() / ".equation_solver"
DEFAULT_DB_PATH = APP_DIR / "history.db"


def get_db_path(db_path: str | os.PathLike[str] | None = None) -> Path:
    if db_path is not None:
        return Path(db_path).expanduser()
    return Path(os.environ.get("EQUATION_DB_PATH", DEFAULT_DB_PATH)).expanduser()


def init_db(db_path: str | os.PathLike[str] | None = None) -> Path:
    path = get_db_path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS equations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                kind TEXT NOT NULL CHECK (kind IN ('linear', 'quadratic')),
                a REAL NOT NULL, b REAL NOT NULL, c REAL,
                equation TEXT NOT NULL, result TEXT NOT NULL
            )
        """)
        conn.commit()
    return path


def format_timestamp(stored_ts: str, tz_name: str | None = None) -> str:
    try:
        dt = datetime.fromisoformat(stored_ts)
    except ValueError:
        return stored_ts
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    name = tz_name if tz_name is not None else os.environ.get("EQUATION_TIMEZONE")
    try:
        tz = ZoneInfo(name) if name and name.lower() != "local" else None
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Unknown timezone: {name!r}") from exc
    converted = dt.astimezone(tz) if tz else dt.astimezone()
    return f"{converted:%Y-%m-%d %H:%M} {converted.tzname() or 'LOCAL'}"


def save_equation(*, kind: str, a: float, b: float, c: float | None,
                  equation: str, result: str,
                  db_path: str | os.PathLike[str] | None = None) -> int:
    path = init_db(db_path)
    with closing(sqlite3.connect(path)) as conn:
        cursor = conn.execute("""
            INSERT INTO equations (created_at, kind, a, b, c, equation, result)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now(timezone.utc).isoformat(timespec="seconds"),
              kind, a, b, c, equation, result))
        conn.commit()
        return int(cursor.lastrowid)


def fetch_history(limit: int = 50, db_path: str | os.PathLike[str] | None = None,
                  tz_name: str | None = None) -> list[dict[str, Any]]:
    if limit < 1:
        raise ValueError("limit must be at least 1")
    path = init_db(db_path)
    with closing(sqlite3.connect(path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT id, created_at, kind, a, b, c, equation, result
            FROM equations ORDER BY id DESC LIMIT ?
        """, (limit,)).fetchall()
    items = [dict(row) for row in rows]
    for item in items:
        item["display_time"] = format_timestamp(item["created_at"], tz_name)
    return items


def clear_history(db_path: str | os.PathLike[str] | None = None) -> int:
    with closing(sqlite3.connect(init_db(db_path))) as conn:
        cursor = conn.execute("DELETE FROM equations")
        conn.commit()
        return int(cursor.rowcount)
