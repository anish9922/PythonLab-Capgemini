employee = {
    "id": 101,
    "name": "Rahul",
}

employee["salary"] = 50000
employee["department"] = "IT"

print(employee)


# The update() method adds or updates multiple key-value pairs 
employee.update({"salary": 60000, "department": "HR", "location": "Pune"})
print(employee)
