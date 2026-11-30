"""Display formatting helpers."""


def format_currency(cents: int, currency: str = "EUR") -> str:
    """Format an integer amount of cents, e.g. 1999 -> '19.99 EUR'."""
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{whole}.{frac:02d} {currency}"
