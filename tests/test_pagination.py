from app.pagination import page_count


def test_page_count_rounds_up():
    assert page_count(11, 5) == 3


def test_page_count_exact():
    assert page_count(10, 5) == 2
