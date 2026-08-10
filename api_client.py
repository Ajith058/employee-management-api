import requests

employee={
    "id": 10,
"name": "Ajith",
"age": 30,
"department": "IT"
}
response_delete=requests.delete(
    "http://127.0.0.1:5000/employees/10",
)
print(f"Status Code: {response_delete.status_code}")
# response = requests.get(
#    "http://127.0.0.1:5000/employees/10"
# )

# if response_delete.status_code == 200:
#     employee = response.json()

#     print(
#         f"ID: {employee['id']}, "
#         f"Name: {employee['name']}, "
#         f"Age: {employee['age']}, "
#         f"Department: {employee['department']},"
#         f"Status Code: {response.status_code}"
#     )
