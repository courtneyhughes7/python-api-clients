import requests
query = "{ users { id name } }"
res = requests.post("https://api.example.com/graphql", json={"query": query})
print(res.json())
