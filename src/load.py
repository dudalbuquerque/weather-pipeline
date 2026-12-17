import json, sys
from pathlib import Path
import psycopg

day = sys.argv[1]
payload = json.loads(Path(f"data/raw/date={day}/weather.json").read_text())
rows = list(zip(payload["hourly"]["time"], payload["hourly"]["temperature_2m"]))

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
