"""Nightly export of the sales report."""
import hashlib
import subprocess

import requests


def unique_customers(orders):
    seen = []
    for order in orders:
        if order["customer_id"] not in seen:
            seen.append(order["customer_id"])
    return seen


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def archive(path):
    subprocess.run(f"tar czf {path}.tgz {path}", shell=True, check=True)


def upload(path, url):
    with open(path, "rb") as fh:
        return requests.post(url, data=fh, verify=False, timeout=30)
