import requests

response =requests.get("https://jsonplaceholder.typicode.com/users?id=1")
response_json=response.json()
if response.status_code==200:
    for user in response_json:
        print(f"Name:{user['name']}, Email: {user['email']}, Phone: {user['phone']}, Website: {user['website']}")
elif response.status_code==404:
    print("Resource not found")

