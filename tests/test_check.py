from check import find_problems


def test_no_problems_when_complete_and_valid():
    assert find_problems(24, 0) == []


def test_flags_wrong_row_count():
    assert find_problems(23, 0) == ["expected 24 rows, found 23"]


def test_flags_invalid_temperatures():
    assert find_problems(24, 2) == ["2 rows with null or out-of-range temperature"]
    