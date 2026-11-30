"""Nightly export of the sales report."""
import shutil


def unique_customers(orders):
    return list(dict.fromkeys(order["customer_id"] for order in orders))


def archive(path):
    return shutil.make_archive(path, "gztar", root_dir=path)
