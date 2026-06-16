import requests
import json

#using jsonplaceholder to play around with posting
r1 = requests.post("https://jsonplaceholder.typicode.com/posts", json={"title":"my post", "body": "meowmeowmeowmeow", "userId":1})

print(json.dumps(r1.json(), indent=4))