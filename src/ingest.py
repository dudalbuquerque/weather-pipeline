import json, sys
from pathlib import Path
import requests

day = sys.argv[1]  # e.g. 2026-12-16
response = requests.get("https://api.open-meteo.com/v1/forecast", params={
    "latitude": -23.55, "longitude": -46.63,
    "hourly": "temperature_2m",
    "start_date": day, "end_date": day,
}, timeout=30)
response.raise_for_status()

output_dir = Path(f"data/raw/date={day}")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "weather.json").write_text(json.dumps(response.json()))
print("saved to", output_dir)
