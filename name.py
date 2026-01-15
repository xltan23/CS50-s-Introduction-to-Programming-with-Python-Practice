import sys
import json
import requests

# try:
#     print("hello, my name is", sys.argv[1])
# except IndexError:
#     print("Too few arguments")

# if len(sys.argv) > 2:
#     sys.exit("Too many arguments")
# elif len(sys.argv) < 2:
#     sys.exit("Not enough arguments")
# else:
#     print("hello, my name is", sys.argv[1])

city = sys.argv[1]
# response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=c3371f138d3beeb189b06c777a381f1a")
# print(json.dumps(response.json(), indent=2))
try:
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        {"q": city, "appid": "c3371f138d3beeb189b06c777a381f1a"},
    )
    response.raise_for_status()
except requests.HTTPError:
    sys.exit("Could not retrieve weather data.")


r = response.json()
print(r["main"]["temp"])
