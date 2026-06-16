import requests
import json 
import os

# chose nasa
#	http://api.nasa.gov/

#there's no post requests so i'll just do a get

API_KEY = os.environ.get("NASA_API_KEY")
response = requests.get('https://api.nasa.gov/planetary/apod', {"api_key": API_KEY})
print(json.dumps(response.json(), indent=4))