import sys

import psycopg

EXPECTED_ROWS = 24
MIN_TEMP, MAX_TEMP = -10, 50


def find_problems(total, invalid):
    problems = []
    if total != EXPECTED_ROWS:
        problems.append(f"expected {EXPECTED_ROWS} rows, found {total}")
    if invalid:
        problems.append(f"{invalid} rows with null or out-of-range temperature")
    return problems


def main(day):
    with psycopg.connect() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT count(*),
                   count(*) FILTER (
                       WHERE temperature_c IS NULL
                          OR temperature_c NOT BETWEEN %s AND %s
                   )
            FROM weather_hourly
            WHERE observed_at_utc::date = %s::date
        """, (MIN_TEMP, MAX_TEMP, day))
        row = cur.fetchone()
        if row is None:
            raise SystemExit(f"check query returned no result for {day}")
        total, invalid = row

    problems = find_problems(total, invalid)
    if problems:
        raise SystemExit(f"data quality check failed for {day}: " + "; ".join(problems))
    print(f"data quality check passed for {day}")


if __name__ == "__main__":
    main(sys.argv[1])

