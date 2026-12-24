import requests
session = requests.Session()
session.headers.update({"User-Agent": "MyClient/1.0"})
res = session.get("https://api.example.com/data")
print(res.json())
