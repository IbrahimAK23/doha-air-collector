# Doha Air Collector

## What it does
Collects weather (temperature, humidity) and air quality (AQI, PM2.5, PM10)
for 5 cities (Doha, Dubai, Tokyo, Kyoto, Osaka) every hour from the
OpenWeatherMap API, and appends each reading to a CSV file.
Errors are logged to `weather.log`; if one city fails, the others still run.

## Setup
1. Create and activate a virtual environment:
   `python -m venv .venv`
2. Install the requirements:
   `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your own OpenWeatherMap API key.

## How to run
`python main.py`
It runs every hour until you stop it with Ctrl + C.

## Files
- `main.py`: runs the hourly loop and handles errors
- `fetch.py`: gets weather and air pollution data for one city
- `storage.py`: saves each reading as a row in the CSV