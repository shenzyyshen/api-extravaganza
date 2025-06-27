# Dev Notes

## requests library
- `requests.get(url)` returns a Response object
- `response.json()` parses the body as JSON — remember the parentheses
- `response.headers` is a dict-like object for inspecting response headers

## CORS Headers
- `Access-Control-Allow-Origin` tells the browser which origins are allowed
- OpenWeatherMap doesn't set this header on direct API responses (server-to-server only)
- CORS is only relevant in browser environments, not Python scripts
