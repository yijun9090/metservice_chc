import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from weather_api import get_weather

BRONZE_DIR = Path("data") / "bronze" / "weather"


def save_raw(data, timestamp):
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    out_path = BRONZE_DIR / f"weather_{timestamp:%Y%m%d}_{timestamp:%H%M%S}.json"

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f)

    return out_path


now = datetime.now(timezone.utc).replace(microsecond=0)
from_time = now.strftime("%Y-%m-%dT%H:%M:%SZ")
to_time = (now + timedelta(hours=48)).strftime("%Y-%m-%dT%H:%M:%SZ")

data = get_weather(
    lat=-43.52131133719286,
    lon=172.58083088210537,
    variables=[
        "air.temperature.at-2m"
    ],
    from_time=from_time,
    to_time=to_time
)


print(data)

if data is None:
    raise SystemExit(1)

save_raw(data, now)

temperature_k = data["variables"]["air.temperature.at-2m"]["data"]
print(temperature_k)

temperatures = [round(temp - 273.15, 1) for temp in temperature_k]


times = data["dimensions"]["time"]["data"]

for time, temp in zip(times, temperatures):
    print("     Time                   temp")
    print(time, temp)
