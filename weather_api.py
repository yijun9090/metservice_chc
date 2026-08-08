import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

BASE_URL = "https://forecast-v2.metoceanapi.com/point/time"


def get_weather(lat, lon, variables, from_time, to_time):

    params = {
        "lat": lat,
        "lon": lon,
        "variables": variables,
        "from": from_time,
        "to": to_time,
        "interval": "1h"
    }

    headers = {
        "Accept": "application/json",
        "x-api-key": API_KEY
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("API timeout")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

    return None