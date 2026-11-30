import pytest

from app.formatting import format_currency, format_percent


def test_format_currency_negative():
    assert format_currency(-1999) == "-19.99 EUR"


def test_format_percent_default_digits():
    assert format_percent(0.256) == "25.6%"


def test_format_percent_zero_digits():
    assert format_percent(0.5, digits=0) == "50%"


def test_format_percent_rejects_negative_digits():
    with pytest.raises(ValueError):
        format_percent(0.5, digits=-1)
