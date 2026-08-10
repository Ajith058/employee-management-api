from flask import Flask, jsonify, request
import json

import requests

app = Flask(__name__)
secret_key = 12345

def load_employees():
    try:
        with open("employees.json", "r") as file:
            employee_details = json.load(file)
    except FileNotFoundError:
        employee_details = []

    return employee_details


def save_employees(employee_details):
    with open("employees.json", "w") as file:
        json.dump(employee_details, file, indent=4)


def find_employee_by_id(employee_id):
    employee_details = load_employees()

    for employee in employee_details:
        if employee["id"] == employee_id:
            return employee

    return None


def validate_employee_data(employee):
    required_fields = ["id", "name", "age", "department"]

    for field in required_fields:
        if field not in employee:
            return field

    return None


@app.route("/employees")
def get_employees():

    employee_details = load_employees()

    return jsonify(employee_details), 200


@app.route("/employees/<int:employee_id>")
def get_employeeById(employee_id):

    employee = find_employee_by_id(employee_id)
    secret=request.header.get("Authorization", f"Bearer {secret_key}")
    if secret==secret_key:
        if employee:
         return jsonify(employee), 200

        return jsonify({
        "message": "Employee not found"
    }), 404
    return jsonify({
        "message": "Unauthorized access"}),401


@app.route("/employees", methods=["POST"])
def create_employees():

    employee_details = load_employees()

    employee = request.get_json()

    missing_field = validate_employee_data(employee)

    if missing_field is None:

        
        if employee_exist(employee["id"]):
                return jsonify({
                    "message": "Employee with this ID already exists"
                }), 400

        employee_details.append(employee)

        save_employees(employee_details)

        return jsonify({
            "message": "Employee created successfully"
        }), 201

    return jsonify({
        "message": f"{missing_field} is required"
    }), 400


@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):

    employee_details = load_employees()

    employee = find_employee_by_id(employee_id)

    if employee:

        employee_details.remove(employee)

        save_employees(employee_details)

        return jsonify({
            "message": "Employee deleted successfully"
        }), 200

    return jsonify({
        "message": "Employee not found"
    }), 404


@app.route("/employees/<int:employee_id>", methods=["PUT"])
def update_employee(employee_id):

    employee_details = load_employees()

    employee_input = request.get_json()

    employee = find_employee_by_id(employee_id)

    if employee:

        employee.update(employee_input)

        save_employees(employee_details)

        return jsonify({
            "message": "Employee updated successfully"
        }), 200

    return jsonify({
        "message": "Employee not found"
    }), 404


@app.route("/employees/department/<string:department_name>")
def get_employees_by_department(department_name):

    employee_details = load_employees()

    matching_employees = []

    for employee in employee_details:
        if employee["department"].lower() == department_name.lower():
            matching_employees.append(employee)

    return jsonify(matching_employees), 200


def employee_exist(employee_id):
    employee = find_employee_by_id(employee_id)

    if employee:
        return True

    return False
    
if __name__ == "__main__":
    app.run(debug=True)
