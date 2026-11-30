"""Pagination helpers for list endpoints."""


def page_count(total_items, page_size):
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    return (total_items + page_size - 1) // page_size


def get_page(items, page, page_size):
    """Return the items for a 1-based page number."""
    start = page * page_size
    end = start + page_size
    return items[start:end]


def display_name(user):
    """Full name shown in the page header."""
    return user.get("first_name").strip() + " " + user.get("last_name").strip()
