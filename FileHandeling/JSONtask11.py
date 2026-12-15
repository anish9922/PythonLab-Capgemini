# 1. Reading JSON Data 
# import json 
# with open("employee.json", "r", encoding="utf-8") as file: 
#     employee = json.load(file) 
# print(employee["name"]) 
# print(employee["department"]) 
# print(employee["salary"]) 

# 2. Writing JSON Data
import json

employee = {
    "id": 101,
    "name": "Rahul",
    "department": "IT",
    "salary": 50000
}

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)

