from dotenv import dotenv_values
import requests
from requests.auth import HTTPBasicAuth

env_values = dotenv_values()

API_KEY = env_values["API_KEY"]
url = "https://www.reed.co.uk/api/1.0/search"

params = {
    "keywords": "Junior data analyst engineer graduate",
    "locationName": "London"
}

response = requests.get(
    url,
    params=params,
    auth=HTTPBasicAuth(API_KEY, "")
)

print(response.status_code)
print(response.text)
