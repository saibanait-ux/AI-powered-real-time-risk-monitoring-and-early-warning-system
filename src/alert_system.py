def generate_alerts(current, forecast):
    """Generate project alerts using configured thresholds."""

    alerts = []

    # Current temperature alert
    temperature = current.get("temperature")

    if temperature is not None and temperature >= 40:
        alerts.append(
            "HIGH TEMPERATURE ALERT: Temperature is 40°C or above."
        )

    # Current humidity alert
    humidity = current.get("humidity")

    if humidity is not None and humidity >= 85:
        alerts.append(
            "HIGH HUMIDITY ALERT: Humidity is 85% or above."
        )

    # Current rain probability alert
    rain = current.get("rain_probability")

    if rain is not None and rain >= 70:
        alerts.append(
            "RAIN ALERT: Rain probability is 70% or above."
        )

    # Forecast-based alerts
    for day in forecast:

        if day.get("max_temp") is not None:
            if day["max_temp"] >= 40:
                alerts.append(
                    f"HIGH TEMPERATURE FORECAST: "
                    f"{day['date']} may reach "
                    f"{day['max_temp']}°C."
                )

        if day.get("rain_probability") is not None:
            if day["rain_probability"] >= 70:
                alerts.append(
                    f"RAIN FORECAST ALERT: "
                    f"{day['date']} has "
                    f"{day['rain_probability']}% rain probability."
                )

    if not alerts:
        alerts.append(
            "No project alerts. Weather conditions are below "
            "the configured alert thresholds."
        )

    return alerts
  
