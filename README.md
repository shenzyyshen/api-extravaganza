# API Extravaganza

Practicing HTTP requests in Python using the OpenWeatherMap API.

## Setup

1. Get a free API key from [openweathermap.org](https://openweathermap.org)
2. Copy `.env.example` to `.env` and fill in your key and coordinates
3. Install dependencies: `pip install -r requirements.txt`

## What it does

- Makes a `GET` request to the OpenWeatherMap `/weather` endpoint
- Saves the full JSON response to `weather.json`
- Inspects the `Access-Control-Allow-Origin` header
- Makes a `POST` request and logs the status and response body
