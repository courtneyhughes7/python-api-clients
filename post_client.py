import requests
res = requests.post("https://api.example.com/data", json={"name": "Alice"})
print(res.status_code)
