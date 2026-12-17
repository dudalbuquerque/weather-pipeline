import json
import sys
from pathlib import Path
import psycopg

def to_rows(payload):
    hourly = payload["hourly"]
    return list(zip(hourly["time"], hourly["temperature_2m"], strict=True))

def main(day):
    path = Path(f"data/raw/date={day}/weather.json")
    rows = to_rows(json.loads(path.read_text()))

    with psycopg.connect() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS weather_hourly (
                observed_at_utc timestamp PRIMARY KEY,
                temperature_c numeric
            )
        """)
        cur.executemany("""
            INSERT INTO weather_hourly VALUES (%s, %s)
            ON CONFLICT (observed_at_utc)
            DO UPDATE SET temperature_c = EXCLUDED.temperature_c
        """, rows)

    print(f"loaded {len(rows)} rows for {day}")


if __name__ == "__main__":
    main(sys.argv[1])
