import sys
from pathlib import Path

# Make project modules available
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from src.weather_api import collect_weather
from src.alert_system import generate_alerts
from src.data_analysis import generate_weather_report
from src.visualization import create_visualizations


def display_weather(weather_data):

    city = weather_data["city"]
    current = weather_data["current"]
    forecast = weather_data["forecast"]

    print("\n" + "=" * 55)
    print("       WEATHER FORECAST & ALERT APPLICATION")
    print("=" * 55)

    print("\nCITY:", city)
    print("DATA SOURCE:", weather_data["source"])
    print(weather_data["note"])

    print("\nCURRENT WEATHER")
    print("-" * 40)

    print(f"Temperature: {current['temperature']}°C")
    print(f"Feels Like: {current['feels_like']}°C")
    print(f"Humidity: {current['humidity']}%")
    print(f"Wind Speed: {current['wind_speed']} km/h")
    print(f"Precipitation: {current['precipitation']} mm")
    print(f"Rain Probability: {current['rain_probability']}%")
    print(f"Condition: {current['condition']}")

    print("\nFIVE-DAY FORECAST")
    print("-" * 55)

    for day in forecast:

        print(
            f"{day['date']} | "
            f"Min: {day['min_temp']}°C | "
            f"Max: {day['max_temp']}°C | "
            f"Rain: {day['rain_probability']}% | "
            f"Precipitation: {day['precipitation']} mm"
        )


def main():

    print("\nWEATHER FORECAST & ALERT APPLICATION")

    city = input("\nEnter city name: ").strip()

    if not city:
        print("Please enter a valid city name.")
        return

    # True = Live API with automatic sample fallback
    # False = Sample simulation only
    prefer_live = True

    weather_data = collect_weather(
        city,
        prefer_live=prefer_live
    )

    display_weather(weather_data)

    # Generate alerts
    alerts = generate_alerts(
        weather_data["current"],
        weather_data["forecast"]
    )

    print("\nWEATHER ALERTS")
    print("-" * 40)

    for alert in alerts:
        print("*", alert)

    # Generate CSV and text reports
    csv_path, summary_path = generate_weather_report(
        weather_data,
        alerts
    )

    # Generate charts
    temperature_path, rainfall_path = create_visualizations(
        weather_data["city"],
        weather_data["forecast"]
    )

    print("\nGENERATED PROJECT FILES")
    print("-" * 40)

    print("CSV Report:", csv_path)
    print("Text Summary:", summary_path)
    print("Temperature Chart:", temperature_path)
    print("Rainfall Chart:", rainfall_path)

    print("\nPROJECT EXECUTION COMPLETED SUCCESSFULLY!")
    print("=" * 55)


if __name__ == "__main__":
    main()
  
