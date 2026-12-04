"""Laboratório local de login; sem servidor ou dependências externas."""

import hashlib
import hmac
import secrets
import sqlite3


def password_hash(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


def create_lab() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT PRIMARY KEY, salt BLOB, digest BLOB)")
    salt = secrets.token_bytes(16)
    db.execute(
        "INSERT INTO users VALUES (?, ?, ?)",
        ("aluno", salt, password_hash("senha-ficticia", salt)),
    )
    return db


def login(db: sqlite3.Connection, username: str, password: str) -> bool:
    row = db.execute(
        "SELECT salt, digest FROM users WHERE username = ?", (username,)
    ).fetchone()
    return bool(row and hmac.compare_digest(password_hash(password, row[0]), row[1]))
