import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "outputs"


def create_forecast_dataframe(forecast):
    """Convert forecast records into a Pandas DataFrame."""

    return pd.DataFrame(forecast)


def generate_weather_report(weather_data, alerts):
    """Generate CSV and text analysis reports."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    city = weather_data["city"]
    current = weather_data["current"]
    forecast = weather_data["forecast"]

    records = []

    # Current weather record
    records.append({
        "city": city,
        "record_type": "Current",
        "date": "Current",
        "min_temp": current["temperature"],
        "max_temp": current["temperature"],
        "humidity": current["humidity"],
        "wind_speed": current["wind_speed"],
        "precipitation": current["precipitation"],
        "rain_probability": current["rain_probability"],
        "condition": current["condition"]
    })

    # Forecast records
    for day in forecast:

        records.append({
            "city": city,
            "record_type": "Forecast",
            "date": day["date"],
            "min_temp": day["min_temp"],
            "max_temp": day["max_temp"],
            "humidity": None,
            "wind_speed": day["wind_speed"],
            "precipitation": day["precipitation"],
            "rain_probability": day["rain_probability"],
            "condition": "Forecast"
        })

    df = pd.DataFrame(records)

    csv_path = OUTPUT_DIR / "weather_report.csv"
    df.to_csv(csv_path, index=False)

    # Generate summary
    summary_path = OUTPUT_DIR / "weather_analysis_summary.txt"

    with open(summary_path, "w", encoding="utf-8") as file:

        file.write("WEATHER ANALYSIS SUMMARY\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"City: {city}\n")
        file.write(f"Data Source: {weather_data['source']}\n")
        file.write(
            f"Current Temperature: {current['temperature']}°C\n"
        )
        file.write(
            f"Humidity: {current['humidity']}%\n"
        )
        file.write(
            f"Wind Speed: {current['wind_speed']} km/h\n"
        )
        file.write(
            f"Condition: {current['condition']}\n\n"
        )

        file.write("WEATHER ALERTS\n")
        file.write("-" * 40 + "\n")

        for alert in alerts:
            file.write(alert + "\n")

        file.write("\nFORECAST SUMMARY\n")
        file.write("-" * 40 + "\n")

        for day in forecast:

            file.write(
                f"{day['date']} | "
                f"Min: {day['min_temp']}°C | "
                f"Max: {day['max_temp']}°C | "
                f"Rain: {day['rain_probability']}%\n"
            )

    return csv_path, summary_path
  
