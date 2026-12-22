import requests
headers = {"Authorization": "Bearer TOKEN"}
res = requests.get("https://api.example.com/me", headers=headers)
print(res.json())
