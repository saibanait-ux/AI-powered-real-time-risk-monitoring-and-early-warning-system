🌦️ Weather Forecast & Alert Application

A Python-based weather monitoring application that integrates the Open-Meteo API to retrieve live weather information, analyze forecasts, generate automated weather alerts, and create reports and visualizations.

📌 Project Overview

The Weather Forecast & Alert Application monitors weather conditions for different cities using Python and the Open-Meteo API.

It analyzes temperature, humidity, rainfall probability, precipitation, and wind speed to identify potentially risky weather conditions.

The application supports live API integration and virtual simulation using sample weather data.

🎯 Problem Statement

Changing weather conditions can affect agriculture, transportation, logistics, travel, and daily activities.

This project addresses the need for accessible weather monitoring by providing forecast analysis, threshold-based alerts, and automated reports.

🏢 Industry Relevance

This application demonstrates practical concepts used in:

- Agriculture: Weather monitoring for farming activities.
- Transportation: Monitoring rainfall and weather conditions.
- Logistics: Supporting weather-based delivery planning.
- Travel: Checking weather forecasts before journeys.
- Event Management: Monitoring outdoor event conditions.
- Business Operations: Supporting weather-based planning.

✨ Key Features

- Live weather information through Open-Meteo API.
- City-based weather search.
- Current temperature and humidity monitoring.
- Five-day weather forecast.
- Rain probability analysis.
- High-temperature alerts.
- High-humidity alerts.
- Rain probability alerts.
- Automatic fallback to sample weather data.
- CSV weather report generation.
- Text-based analysis summary.
- Temperature and rainfall charts.
- Optional dashboard extension.

🛠️ Technology Stack

Technology| Purpose
Python| Application development
Open-Meteo API| Weather data provider
Requests| API integration
JSON| API response handling
Pandas| Data processing
Matplotlib| Data visualization
CSV| Report generation

📁 Project Structure

Weather-Forecast-Alert-Application/
│
├── data/
│   └── sample_weather.csv
│
├── src/
│   ├── __init__.py
│   ├── weather_api.py
│   ├── alert_system.py
│   ├── data_analysis.py
│   └── visualization.py
│
├── outputs/
│
├── images/
│
├── reports/
│
├── docs/
│
├── main.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md

🌐 API Integration

This project uses the Open-Meteo API.

Official website: https://open-meteo.com/

The application uses:

- Geocoding API: Finds city coordinates.
- Forecast API: Retrieves current weather and forecast information.

Basic Open-Meteo requests used in this project do not require an API key.

API Endpoints

Geocoding:

https://geocoding-api.open-meteo.com/v1/search

Weather Forecast:

https://api.open-meteo.com/v1/forecast

⚙️ Installation

Install the required libraries:

pip install -r requirements.txt

Or install them individually:

pip install requests pandas matplotlib

▶️ How to Run

1. Live API Mode

Open "main.py" and ensure:

prefer_live = True

Run:

python main.py

Enter a city name when prompted.

Example:

Enter city name: Pune

The application retrieves live weather data. If the API request fails, it attempts to use the sample dataset.

2. Simulation Mode

Open "main.py" and change:

prefer_live = True

To:

prefer_live = False

Run:

python main.py

The application now uses the sample dataset in "data/sample_weather.csv".

📊 Sample Output

WEATHER FORECAST & ALERT APPLICATION

Enter city name: Pune

CURRENT WEATHER

City: Pune
Temperature: 29°C
Humidity: 58%
Wind Speed: 12 km/h
Condition: Clear Sky

FIVE-DAY FORECAST

Date        Min Temp    Max Temp    Rain Probability
Day 1       21°C        30°C        10%
Day 2       22°C        31°C        20%
Day 3       21°C        29°C        15%

WEATHER ALERTS

No project alerts.

PROJECT EXECUTION COMPLETED SUCCESSFULLY!

Note: This is illustrative output. Actual values depend on the live API response or sample dataset.

🚨 Alert Conditions

The application uses the following configurable project thresholds:

Weather Parameter| Alert Threshold
Temperature| 40°C or above
Humidity| 85% or above
Rain Probability| 70% or above

These thresholds are for educational demonstration and are not official meteorological warnings.

📁 Generated Reports

After running the application, the following files are generated:

File| Description
"outputs/weather_report.csv"| Current and forecast weather records
"outputs/weather_analysis_summary.txt"| Weather analysis and alerts
"images/temperature_chart.png"| Temperature forecast chart
"images/rainfall_chart.png"| Rainfall visualization

🖼️ Project Screenshots

Add your actual screenshots to the "images/" folder.

Current Weather Output

"Current Weather" (images/current_weather.png)

Weather Forecast

"Forecast Output" (images/forecast_output.png)

Weather Alerts

"Alert Output" (images/alert_output.png)

Temperature Visualization

"Temperature Chart" (images/temperature_chart.png)

Rainfall Visualization

"Rainfall Chart" (images/rainfall_chart.png)

🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and modular development.
- REST API integration.
- JSON response handling.
- Weather data retrieval and processing.
- Pandas data analysis.
- Conditional logic and automated alerts.
- API error handling and sample-data fallback.
- Data visualization using Matplotlib.
- CSV and text report generation.
- GitHub project development and documentation.

🔮 Future Enhancements

- Interactive Streamlit dashboard.
- Air Quality Index (AQI) monitoring.
- Email and SMS weather notifications.
- Scheduled automatic weather monitoring.
- Weather history database.
- Interactive weather maps.
- Advanced forecasting and analytics.

⚠️ Disclaimer

This is an educational project developed for learning and demonstration purposes. Weather alerts are generated using configurable project thresholds and should not replace official weather forecasts or emergency warnings.

👨‍💻 Author

Developed as a Python project demonstrating API integration, data analysis, automation, and visualization.

⭐ Support

If you find this project useful, consider giving the repository a star!
