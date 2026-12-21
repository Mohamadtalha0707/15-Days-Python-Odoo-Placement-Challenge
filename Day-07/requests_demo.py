
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    user = response.json()

    print("API request successful!")
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
else:
    print("API request failed!")
    print("Status code:", response.status_code)
