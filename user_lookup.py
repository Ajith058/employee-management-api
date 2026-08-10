import requests
response=requests.get("https://jsonplaceholder.typicode.com/users")
response_json=response.json()
def smallest(response_json):
    smallest_user=response_json[0]
    for user in response_json:
        if user['age']<smallest_user['age']:
            smallest_user=user
    return smallest_user

def largest(response_json):
    largest_user=response_json[0]
    for user in response_json:
        if user['age']>largest_user['age']:
            largest_user=user
    return largest_user

small=smallest(response_json)
large=largest(response_json)
print(f"Youngest one {small} Oldest one {large}")
