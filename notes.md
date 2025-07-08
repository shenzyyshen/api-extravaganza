# Dev Notes

## requests library
- `requests.get(url)` returns a Response object
- `response.json()` parses the body as JSON — remember the parentheses
- `response.headers` is a dict-like object for inspecting response headers

## CORS Headers
- `Access-Control-Allow-Origin` tells the browser which origins are allowed
- OpenWeatherMap doesn't set this header on direct API responses (server-to-server only)
- CORS is only relevant in browser environments, not Python scripts

## POST Requests
- `requests.post(url, json=data)` sends JSON in the request body
- OpenWeatherMap is a read-only API — POST returns 405 Method Not Allowed
- POST is useful for APIs that accept data (e.g. creating resources)

## JSON File Output
- `json.dump(data, file, indent=4)` writes pretty-printed JSON
- The `with open(...)` pattern ensures the file is closed properly after writing
