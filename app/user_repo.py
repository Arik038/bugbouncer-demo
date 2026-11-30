"""User lookups for the account service."""
import sqlite3


def get_connection(path="users.db"):
    return sqlite3.connect(path)


def find_user(conn, user_id):
    cur = conn.cursor()
    cur.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()
