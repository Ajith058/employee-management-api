import requests


def load_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    response_json = response.json()
    return response_json


def show_AllUsers():
    users = load_users()
    for user in users:
        print(user)


def return_user_with_highest_id():
    users = load_users()
    highest_id_user = users[0]
    for user in users:
        if user["id"] > highest_id_user["id"]:
            highest_id_user = user
    return highest_id_user


def find_user_by_name(name):
    users = load_users()
    for user in users:
        if user["name"] == name:
            return user
    return None


def find_user_by_company(company_name):
    users = load_users()
    for user in users:
        # Note: The API returns company as a dictionary, e.g., user['company']['name']
        if user["company"] ['name']== company_name:
            return user
    return None


while True:
    print(
        "Welcome to User Search Console press respective number to perform action"
    )
    print("1. Show all users")
    print("2. Return user with Highest ID")
    print("3. Find user by name")
    print("4. Find user by company name")
    print("5. Exit")
    input_choice = int(input("Enter your choice: "))

    if input_choice == 1:
        show_AllUsers()
    elif input_choice == 2:
        highest_id_user = return_user_with_highest_id()
        print(f"User with highest ID: {highest_id_user}")
    elif input_choice == 3:
        name = input("Enter the name of the user: ")
        user = find_user_by_name(name)
        if user:
            print(f"User found: {user}")
        else:
            print("User not found.")
    elif input_choice == 4:
        company_name = input("Enter the company name: ")
        user = find_user_by_company(company_name)
        if user:
            print(f"User found: {user}")
        else:
            print("User not found.")
    elif input_choice == 5:
        print("Exiting the program.")
        break
