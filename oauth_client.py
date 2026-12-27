import requests
token = requests.post("https://auth.example.com/token", data={
    "grant_type": "client_credentials",
    "client_id": "id",
    "client_secret": "secret"
}).json()["access_token"]
res = requests.get("https://api.example.com/me", headers={"Authorization": f"Bearer {token}"})
