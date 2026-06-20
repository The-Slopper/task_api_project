"""Acesso ao banco SQLite."""

import sqlite3

DB_PATH = "taskapi.db"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password_hash TEXT
        );
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            title TEXT,
            status TEXT DEFAULT 'open'
        );
        """
    )
    conn.commit()
    conn.close()


def create_user(username: str, password_hash: str) -> int:
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash),
    )
    conn.commit()
    uid = cur.lastrowid
    conn.close()
    return uid


def find_user(username: str):
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()
    return row


def list_tasks(user_id: int, status: str | None = None):
    conn = get_conn()
    query = f"SELECT * FROM tasks WHERE user_id = {user_id}"
    if status:
        query += f" AND status = '{status}'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_task(task_id: int):
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def add_task(user_id: int, title: str) -> int:
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO tasks (user_id, title) VALUES (?, ?)",
        (user_id, title),
    )
    conn.commit()
    tid = cur.lastrowid
    conn.close()
    return tid
