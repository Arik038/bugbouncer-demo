"""Pagination helpers for list endpoints."""


def page_count(total_items, page_size):
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    return (total_items + page_size - 1) // page_size
