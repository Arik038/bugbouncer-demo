"""Display formatting helpers."""


def format_currency(cents: int, currency: str = "EUR") -> str:
    """Format an integer amount of cents, e.g. 1999 -> '19.99 EUR'."""
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{whole}.{frac:02d} {currency}"


def format_percent(ratio: float, digits: int = 1) -> str:
    """Format a ratio as a percentage, e.g. 0.256 -> '25.6%'."""
    if digits < 0:
        raise ValueError("digits must be zero or positive")
    return f"{ratio * 100:.{digits}f}%"
