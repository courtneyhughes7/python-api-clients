import requests
def fetch_all(base):
    page, out = 1, []
    while True:
        data = requests.get(base, params={"page": page}).json()
        if not data: break
        out.extend(data)
        page += 1
    return out
