import requests
import json 
import os

# chose nasa
#	http://api.nasa.gov/
API_KEY = os.environ.get("NASA_API_KEY")

#for the assignment part "Get a POST request working" there's no post requests so i'll just do a get
r1 = requests.get('https://api.nasa.gov/planetary/apod', params={"api_key": API_KEY})
print("=== Assignment part one: got NASA's Astronomy Picture of the Day ===")
print("status code: " + str(r1.status_code))
print(json.dumps(r1.json(), indent=4))

#for the assignment part "Add a Get request" we already have a get request of course but I'll add another
r2 = requests.get('https://api.nasa.gov/EPIC/api/natural/date/2026-02-09', params={"api_key": API_KEY})
print("=== Assignment part two: got data for pictures taken on 02/09/2026. (only prints json for one picture) ===")
print("status code: " + str(r2.status_code))
print(json.dumps(r2.json()[0], indent=4))