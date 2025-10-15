import requests

url = "http://localhost:5000/me"

response = requests.get(url).json()
print(response)
