import sqlite3
from pathlib import Path


def get_db_path():
    return Path("shortener.db")


def get_connection():
    return sqlite3.connect(get_db_path())


def init_db():
    with get_connection() as conn:
        conn.execute(
        """CREATE TABLE IF NOT EXISTS links (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT UNIQUE NOT NULL,
        url TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )"""
    )