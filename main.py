

import requests
import json

api_key = "7d8f853140fe762188f29aa3b355dc1b"


url = "https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API key}"

response = requests.get(url)
data = response.json

with open("weather.json", "w") as file:
  json.dump(data, file, indent=4)

headers = response.headers
print(f"Access--control-Allow-Orgin header: {headers.get('Access-Control-Allow-Orgin')}")

post_response = request.post("https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API key}")

print(" Post request result: ")
print(f"status code: {post_response.status_code}")
print(f"Response body: {post_response.text}")