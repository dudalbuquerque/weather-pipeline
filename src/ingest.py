import json
import sys
from pathlib import Path

import requests

URL = "https://api.open-meteo.com/v1/forecast"


def fetch(day):
    response = requests.get(URL, params={
        "latitude": -23.55, "longitude": -46.63,
        "hourly": "temperature_2m",
        "start_date": day, "end_date": day,
    }, timeout=30)
    response.raise_for_status()
    return response.json()


def save(payload, day, base_dir=Path("data/raw")):
    output_dir = base_dir / f"date={day}"
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "weather.json"
    path.write_text(json.dumps(payload))
    return path


def main(day):
    print("saved to", save(fetch(day), day))


if __name__ == "__main__":
    main(sys.argv[1])
