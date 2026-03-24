"""
database/database.py
--------------------
Handles all SQLite database operations for the LinkedIn AI Generator app.
Tables: users, saved_posts, style_profiles
"""

import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "linkedin_app.db")


def get_connection():
    """Return a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row   # lets us access columns by name
    return conn


def init_db():
    """Create all required tables if they don't already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # --- Users table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT    NOT NULL,
            email    TEXT    NOT NULL UNIQUE,
            password TEXT    NOT NULL
        )
    """)

    # --- Saved posts table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_posts (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL,
            title      TEXT,
            content    TEXT    NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # --- Personal style profiles table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS style_profiles (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id         INTEGER NOT NULL UNIQUE,
            tone            TEXT,
            emoji_usage     TEXT,
            structure       TEXT,
            hashtag_count   TEXT,
            paragraph_style TEXT,
            raw_analysis    TEXT,
            updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


# ─────────────────────────────────────────────
# Password helpers
# ─────────────────────────────────────────────

def hash_password(password: str) -> str:
    """Return a SHA-256 hex digest of the given password."""
    return hashlib.sha256(password.encode()).hexdigest()


# ─────────────────────────────────────────────
# User operations
# ─────────────────────────────────────────────

def create_user(name: str, email: str, password: str) -> bool:
    """
    Insert a new user into the database.
    Returns True on success, False if the email already exists.
    """
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hash_password(password))
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False          # email already taken
    finally:
        conn.close()


def authenticate_user(email: str, password: str):
    """
    Verify credentials.
    Returns the user row (as dict) on success, or None on failure.
    """
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM users WHERE email = ? AND password = ?",
        (email, hash_password(password))
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_user_by_id(user_id: int):
    """Fetch a user row by primary key."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


# ─────────────────────────────────────────────
# Saved-posts operations
# ─────────────────────────────────────────────

def save_post(user_id: int, content: str, title: str = "LinkedIn Post") -> int:
    """Save a generated post and return its new id."""
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO saved_posts (user_id, title, content) VALUES (?, ?, ?)",
        (user_id, title, content)
    )
    conn.commit()
    post_id = cursor.lastrowid
    conn.close()
    return post_id


def get_saved_posts(user_id: int) -> list:
    """Return all saved posts for a user, newest first."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM saved_posts WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def delete_post(post_id: int, user_id: int) -> bool:
    """Delete a post (only if it belongs to the given user)."""
    conn = get_connection()
    conn.execute(
        "DELETE FROM saved_posts WHERE id = ? AND user_id = ?",
        (post_id, user_id)
    )
    conn.commit()
    conn.close()
    return True


# ─────────────────────────────────────────────
# Style-profile operations
# ─────────────────────────────────────────────

def save_style_profile(user_id: int, profile: dict) -> bool:
    """
    Upsert a style profile for the user.
    `profile` keys: tone, emoji_usage, structure, hashtag_count,
                    paragraph_style, raw_analysis
    """
    conn = get_connection()
    conn.execute("""
        INSERT INTO style_profiles
            (user_id, tone, emoji_usage, structure, hashtag_count,
             paragraph_style, raw_analysis, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(user_id) DO UPDATE SET
            tone            = excluded.tone,
            emoji_usage     = excluded.emoji_usage,
            structure       = excluded.structure,
            hashtag_count   = excluded.hashtag_count,
            paragraph_style = excluded.paragraph_style,
            raw_analysis    = excluded.raw_analysis,
            updated_at      = CURRENT_TIMESTAMP
    """, (
        user_id,
        profile.get("tone", ""),
        profile.get("emoji_usage", ""),
        profile.get("structure", ""),
        profile.get("hashtag_count", ""),
        profile.get("paragraph_style", ""),
        profile.get("raw_analysis", ""),
    ))
    conn.commit()
    conn.close()
    return True


def get_style_profile(user_id: int):
    """Return the user's style profile dict, or None."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM style_profiles WHERE user_id = ?", (user_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None
