# Using square brackets to access dictionary values []
employee = {
    "id": 101,
    "name": "Rahul",
    "salary": 50000,
    "department": "IT"
}
print(employee["name"])
print(employee["salary"])

# Using get() method to access dictionary values
print(employee.get("name"))
print(employee.get("department"))
