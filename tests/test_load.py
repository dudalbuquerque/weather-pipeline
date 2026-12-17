from load import to_rows


def test_to_rows_pairs_time_and_temperature():
    payload = {"hourly": {"time": ["2026-12-16T00:00"], "temperature_2m": [21.5]}}
    assert to_rows(payload) == [("2026-12-16T00:00", 21.5)]