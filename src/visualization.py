import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "images"


def create_visualizations(city, forecast):
    """Generate and save forecast charts."""

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    dates = [day["date"] for day in forecast]

    temperatures = [
        day["max_temp"] for day in forecast
    ]

    rainfall = [
        day["precipitation"] for day in forecast
    ]

    # Temperature chart
    plt.figure(figsize=(10, 5))

    plt.plot(
        dates,
        temperatures,
        marker="o",
        linewidth=2
    )

    plt.title(f"Temperature Forecast - {city}")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=30)
    plt.grid(True)
    plt.tight_layout()

    temperature_path = IMAGE_DIR / "temperature_chart.png"

    plt.savefig(temperature_path, dpi=150)
    plt.close()

    # Rainfall chart
    plt.figure(figsize=(10, 5))

    plt.bar(
        dates,
        rainfall
    )

    plt.title(f"Rainfall Forecast - {city}")
    plt.xlabel("Date")
    plt.ylabel("Precipitation (mm)")
    plt.xticks(rotation=30)
    plt.grid(axis="y")
    plt.tight_layout()

    rainfall_path = IMAGE_DIR / "rainfall_chart.png"

    plt.savefig(rainfall_path, dpi=150)
    plt.close()

    return temperature_path, rainfall_path
  
