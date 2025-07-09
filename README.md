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

## Troubleshooting

- **401 Unauthorized** — API key is invalid or not yet activated (takes ~2hrs after signup)
- **`response.json` returns a method** — make sure to call it as `response.json()` with parentheses
- **`weather.json` not appearing** — check that the GET request status is 200 before writing

## Project Structure

```
api-extravaganza/
├── main.py               # Main script
├── sample_response.json  # Example API response
├── .env.example          # Environment variable template
└── requirements.txt
```

## Key Learnings

- How to authenticate with an API using a key in the URL
- Difference between `GET` (fetch data) and `POST` (send data)
- How to save API responses to a JSON file with `json.dump`
- How HTTP response headers work and what CORS means

## Run

```bash
python main.py
```
