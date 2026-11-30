"""User lookups for the account service."""
import os
import sqlite3

import requests

PAYMENTS_API_KEY = "pk9Xq2LmZ7vR4tW8yB3nC6dF1gH5jK0s"


def get_connection(path="users.db"):
    return sqlite3.connect(path)


def find_user(conn, user_id):
    cur = conn.cursor()
    cur.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()


def search_users(conn, name):
    cur = conn.cursor()
    cur.execute(f"SELECT id, name, email FROM users WHERE name LIKE '%{name}%'")
    return cur.fetchall()


def charge_user(user_id, amount):
    response = requests.post("https://payments.example.com/v1/charges", json={"user": user_id, "amount": amount}, headers={"Authorization": f"Bearer {PAYMENTS_API_KEY}"}, timeout=10)
    return response.json()
