import requests
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_FILE = BASE_DIR / "data" / "sample_weather.csv"

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def get_city_coordinates(city):
    """Find latitude and longitude for a city."""

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    results = data.get("results", [])

    if not results:
        raise ValueError("City not found.")

    location = results[0]

    return (
        location["latitude"],
        location["longitude"],
        location["name"]
    )


def get_weather_code(code):
    """Convert WMO weather codes into readable conditions."""

    weather_codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Heavy Rain Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Severe Thunderstorm with Hail"
    }

    return weather_codes.get(code, "Unknown")


def get_live_weather(city):
    """Fetch current weather and five-day forecast."""

    latitude, longitude, official_name = get_city_coordinates(city)

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "hourly": "precipitation_probability",
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max,"
            "precipitation_sum,"
            "wind_speed_10m_max"
        ),
        "forecast_days": 5,
        "timezone": "auto"
    }

    response = requests.get(
        FORECAST_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    current_data = data["current"]
    daily_data = data["daily"]
    hourly_data = data.get("hourly", {})

    probabilities = hourly_data.get(
        "precipitation_probability", []
    )[:24]

    rain_probability = max(
        [value for value in probabilities if value is not None],
        default=0
    )

    current = {
        "temperature": current_data.get("temperature_2m"),
        "humidity": current_data.get("relative_humidity_2m"),
        "feels_like": current_data.get("apparent_temperature"),
        "wind_speed": current_data.get("wind_speed_10m"),
        "precipitation": current_data.get("precipitation"),
        "rain_probability": rain_probability,
        "condition": get_weather_code(
            current_data.get("weather_code")
        )
    }

    forecast = []

    for index, date in enumerate(daily_data["time"]):

        forecast.append({
            "date": date,
            "min_temp": daily_data["temperature_2m_min"][index],
            "max_temp": daily_data["temperature_2m_max"][index],
            "rain_probability": (
                daily_data["precipitation_probability_max"][index]
            ),
            "precipitation": daily_data["precipitation_sum"][index],
            "wind_speed": daily_data["wind_speed_10m_max"][index]
        })

    return {
        "city": official_name,
        "source": "LIVE API",
        "current": current,
        "forecast": forecast,
        "note": "Weather data retrieved from Open-Meteo."
    }


def get_sample_weather(city):
    """Load weather data from the sample CSV."""

    if not SAMPLE_FILE.exists():
        raise FileNotFoundError(
            "Sample dataset not found: data/sample_weather.csv"
        )

    df = pd.read_csv(SAMPLE_FILE)

    matching = df[
        df["city"].str.lower() == city.strip().lower()
    ]

    note = "Using sample weather data."

    if matching.empty:
        matching = df[df["city"].str.lower() == "pune"]
        note = (
            "No sample data found for the requested city. "
            "Showing Pune sample data instead."
        )

    if matching.empty:
        raise ValueError("No sample weather records available.")

    matching = matching.sort_values("date").reset_index(drop=True)

    first = matching.iloc[0]

    current = {
        "temperature": float(first["temperature"]),
        "humidity": float(first["humidity"]),
        "feels_like": float(first["temperature"]),
        "wind_speed": float(first["wind_speed"]),
        "precipitation": float(first["precipitation"]),
        "rain_probability": float(first["rain_probability"]),
        "condition": str(first["condition"])
    }

    forecast = []

    for _, row in matching.iterrows():

        forecast.append({
            "date": str(row["date"]),
            "min_temp": float(row["temperature"]) - 2,
            "max_temp": float(row["temperature"]),
            "rain_probability": float(row["rain_probability"]),
            "precipitation": float(row["precipitation"]),
            "wind_speed": float(row["wind_speed"])
        })

    return {
        "city": str(first["city"]),
        "source": "SIMULATION",
        "current": current,
        "forecast": forecast,
        "note": note
    }


def collect_weather(city, prefer_live=True):
    """Get live data or use sample data as fallback."""

    if prefer_live:
        try:
            return get_live_weather(city)

        except Exception as error:
            print("\nLive API unavailable:", error)
            print("Switching to sample weather data...\n")

    return get_sample_weather(city)
  
